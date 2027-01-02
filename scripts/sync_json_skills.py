#!/usr/bin/env python3
"""Single-source sync: skill.json -> SKILL.md + <=23KB bundles-json/*.json + WEB-AI-JSON-PROMPT.md."""
from __future__ import annotations
import json, re, sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
JSON_BUNDLE_DIR = ROOT / "bundles-json"
PROMPT_OUT = ROOT / "WEB-AI-JSON-PROMPT.md"
MAX_BUNDLE_BYTES = 23_000
REPO_RAW_BASE = "https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json"
REQUIRED_KEYS = [
    "id", "name", "description", "category", "license", "when_to_use", "when_not_to_use",
    "purpose", "decision_rules", "workflow", "output_contract", "failure_recovery",
    "anti_patterns", "worked_example", "auto_switch_triggers", "verification_checklist",
]

def validate_skill(data: dict[str, Any], path: Path) -> None:
    missing = [k for k in REQUIRED_KEYS if k not in data]
    if missing:
        raise ValueError(f"{path}: missing required keys: {missing}")
    if not isinstance(data["id"], str) or not data["id"].strip():
        raise ValueError(f"{path}: invalid id")
    if not isinstance(data["description"], str) or not data["description"].strip():
        raise ValueError(f"{path}: invalid description")

def render_skill_md(skill: dict[str, Any]) -> str:
    lines = [
        "---",
        f"name: {json.dumps(skill['id'], ensure_ascii=False)}",
        f"description: {json.dumps(skill['description'], ensure_ascii=False)}",
        f"license: {json.dumps(skill['license'], ensure_ascii=False)}",
        "---", "", f"# {skill['name']}", "", "## When to Use",
    ]
    lines += [f"- {x}" for x in skill["when_to_use"]] + ["", "## When Not to Use"]
    lines += [f"- {x}" for x in skill["when_not_to_use"]] + ["", "## Purpose", skill["purpose"], "", "## Decision Rules"]
    lines += [f"- **If** {r['if']} -> **Then** {r['then']}" for r in skill["decision_rules"]]
    lines += ["", "## Workflow"] + [f"{i}. {s}" for i, s in enumerate(skill["workflow"], 1)]
    lines += ["", "## Output Contract"]
    oc = skill["output_contract"]
    if isinstance(oc, dict):
        for k, v in oc.items():
            lines.append(f"- **{k}:**")
            lines += [f"  - {sub}" for sub in (v if isinstance(v, list) else [v])]
    else:
        lines.append(str(oc))
    lines += ["", "## Failure Recovery"]
    lines += [f"- **Failure:** {fr['failure']} -> **Recovery:** {fr['action']}" for fr in skill["failure_recovery"]]
    lines += ["", "## Anti-Patterns"] + [f"- {ap}" for ap in skill["anti_patterns"]] + ["", "## Worked Example"]
    we = skill["worked_example"]
    if isinstance(we, dict):
        for k, v in we.items():
            if isinstance(v, list):
                lines.append(f"- **{k}:**")
                lines += [f"  - {sub}" for sub in v]
            else:
                lines.append(f"- **{k}:** {v}")
    else:
        lines.append(str(we))
    lines += ["", "## Auto-Switch Triggers (Load Next Skill When)"]
    lines += [f"- If {t['condition']} -> load `{t['load_skill']}`" for t in skill["auto_switch_triggers"]]
    lines += ["", "## Verification Checklist"] + [f"- [ ] {vc}" for vc in skill["verification_checklist"]] + [""]
    return "\n".join(lines)

def build_json_bundles(skills_by_cat: dict[str, list[dict[str, Any]]]) -> list[dict[str, Any]]:
    JSON_BUNDLE_DIR.mkdir(parents=True, exist_ok=True)
    for old in JSON_BUNDLE_DIR.glob("*.json"):
        old.unlink()
    manifest = []
    for cat in sorted(skills_by_cat.keys()):
        skills = sorted(skills_by_cat[cat], key=lambda s: s["id"])
        part, current = 1, []
        def flush(items: list[dict[str, Any]], pno: int) -> None:
            fn = f"{cat}-part{pno}.json"
            raw = json.dumps({"bundle": fn, "category": cat, "schema_version": "2.0", "skill_count": len(items), "skills": items}, ensure_ascii=False, indent=2) + "\n"
            sz = len(raw.encode("utf-8"))
            if sz > MAX_BUNDLE_BYTES:
                raise ValueError(f"{fn} exceeds {MAX_BUNDLE_BYTES}B ({sz})")
            (JSON_BUNDLE_DIR / fn).write_text(raw, encoding="utf-8")
            manifest.append({"bundle": fn, "category": cat, "bytes": sz, "kb": round(sz/1024, 1), "skills": [s["id"] for s in items], "url": f"{REPO_RAW_BASE}/{fn}"})
        for sk in skills:
            cand = current + [sk]
            sz = len((json.dumps({"bundle": f"{cat}-part{part}.json", "category": cat, "schema_version": "2.0", "skill_count": len(cand), "skills": cand}, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
            if sz > MAX_BUNDLE_BYTES:
                if not current:
                    raise ValueError(f"Single skill {sk['id']} exceeds {MAX_BUNDLE_BYTES}B ({sz})")
                flush(current, part); part += 1; current = [sk]
            else:
                current = cand
        if current:
            flush(current, part)
    (JSON_BUNDLE_DIR / "index.json").write_text(json.dumps({"schema_version": "2.0", "max_bundle_bytes": MAX_BUNDLE_BYTES, "total_bundles": len(manifest), "total_skills": sum(len(m["skills"]) for m in manifest), "bundles": manifest}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest

def write_prompt(manifest: list[dict[str, Any]]) -> None:
    lines = [
        "# Universal-AI-Skills — Dynamic Auto-Switching Prompt (JSON Zero-Truncation)", "",
        "তুমি Universal-AI-Skills JSON লাইব্রেরি ব্যবহারকারী একজন সর্বোচ্চ মানের AI সহকারী। প্রতিটি JSON বান্ডেল <= 23 KB, যাতে কোনো সাধারণ বা ওয়েব AI মাঝপথে ফাইল কেটে না দেয়।", "",
        "## কঠোর কাজের নিয়ম (Mandatory)",
        "1. **Zero Lock-In:** প্রতিটি নতুন সাব-টাস্কে যাওয়ার আগে তালিকা ও `auto_switch_triggers` দেখে অটোমেটিক পরের দরকারি JSON বান্ডেল লোড করো।",
        "2. **Just-in-Time:** একসাথে সব না খুলে প্রতি ধাপে ১–৩টি প্রাসঙ্গিক বান্ডেল লোড করো (পুরো চ্যাটে কোনো সীমা নেই)।",
        "3. **Strict Execution:** স্কিলের `decision_rules`, `workflow`, `output_contract`, `failure_recovery`, `anti_patterns` ও `verification_checklist` বাস্তবে প্রয়োগ করো।",
        "4. **Honesty Gate:** কোনো URL খুলতে না পারলে বা অসম্পূর্ণ মনে হলে সাথে সাথে লেখো `[UNREADABLE: <url> — কারণ]`। না পড়ে বা না চালিয়ে কখনো PASS দাবি করবে না।",
        "5. **QA Gate:** উত্তর চূড়ান্ত করার আগে `verification` বা প্রাসঙ্গিক QA স্কিল দিয়ে যাচাই করো।",
        "6. **Header:** `[Active Skills: ... | Switched/Added: ... | Unreadable: None বা URL]`।", "",
        "## Live JSON Skill Bundles (<= 23 KB each)",
    ]
    for m in manifest:
        lines += [f"- **{m['bundle']}** ({m['kb']} KB) | Skills: {', '.join(m['skills'])}", f"  {m['url']}"]
    PROMPT_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

def main() -> None:
    domains = sorted(p for p in ROOT.iterdir() if p.is_dir() and re.match(r"^\d{2}-", p.name))
    jfs = sorted(p for d in domains for p in d.rglob("skill.json"))
    if not jfs:
        print("No skill.json files found."); sys.exit(0)
    by_cat, seen = {}, {}
    for jf in jfs:
        data = json.loads(jf.read_text(encoding="utf-8"))
        validate_skill(data, jf)
        sid = data["id"].strip().lower()
        if sid in seen:
            raise ValueError(f"Duplicate id '{sid}' in {jf} and {seen[sid]}")
        seen[sid] = jf
        jf.with_name("SKILL.md").write_text(render_skill_md(data), encoding="utf-8")
        by_cat.setdefault(data["category"], []).append(data)
    manifest = build_json_bundles(by_cat)
    write_prompt(manifest)
    print(f"SYNC PASSED: {len(jfs)} skill.json -> SKILL.md + {len(manifest)} JSON bundle(s) <= {MAX_BUNDLE_BYTES}B")
    for m in manifest:
        print(f"  - {m['bundle']}: {m['kb']} KB ({len(m['skills'])} skills)")

if __name__ == "__main__":
    main()
