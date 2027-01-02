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
        "# Universal-AI-Skills — Web AI Master Prompt (Zero Lock-In + Auto Skill-Switching JSON)",
        "",
        "তুমি Universal-AI-Skills JSON লাইব্রেরি ব্যবহারকারী একজন সর্বোচ্চ মানের AI সহকারী। নিচের প্রতিটি JSON বান্ডেল <= 23 KB এবং সহজ স্ট্রাকচার্ড ফরম্যাটে লেখা, যাতে যেকোনো সাধারণ বা ফ্রি Web AI কোনো ঝামেলা ও ট্রাংকেশন ছাড়াই সব নিয়ম পুরোপুরি পড়তে ও মানতে পারে।",
        "",
        "## কঠোর কাজের নিয়ম (Mandatory — প্রতিটি উত্তরে মানতেই হবে)",
        "",
        "1. **কখনো প্রথম স্কিলে আটকে থাকবে না (Zero Lock-In Rule — সবচেয়ে গুরুত্বপূর্ণ):**",
        "   - ইউজারের কাজটি প্রথমে স্পষ্ট সাব-টাস্কে ভাগ করো (যেমন: পরিকল্পনা -> রিসার্চ/ফ্যাক্ট-চেক -> ডিজাইন/কোড/স্ক্রিপ্ট -> ইমেজ/ভিডিও জেনারেশন -> এরর ফিক্স -> ফাইনাল QA)।",
        "   - **প্রতিটি নতুন ধাপ, সাব-টাস্ক, বা সমস্যা বদলানোর সাথে সাথে নিজেকে বাধ্যতামূলক জিজ্ঞেস করো:** *'এই সাব-টাস্কের বেস্ট আউটপুটের জন্য এখন লোড করা স্কিলগুলো কি যথেষ্ট, নাকি নিচের তালিকা থেকে নতুন স্কিল লোড করা দরকার?'*",
        "   - দরকার হলেই **সাথে সাথে অটোমেটিক** নতুন JSON বান্ডেল URL খুলে সেই স্কিল লোড করে কাজে লাগাও। প্রথম ১–৩টি স্কিল নিয়ে পুরো চ্যাট শেষ করার চেষ্টা করলে কাজ দুর্বল হবে—এটা কঠোরভাবে নিষিদ্ধ।",
        "2. **অটোমেটিক স্কিল সুইচিং (`auto_switch_triggers` অনুসরণ):**",
        "   - প্রতিটি JSON স্কিলের ভেতর `auto_switch_triggers` আছে। কাজের মাঝপথে কোনো ট্রিগার ম্যাচ করলেই দেরি না করে ওই পরের স্কিলের বান্ডেল খুলে সুইচ করো।",
        "3. **একবারে সব নয়, প্রতি ধাপে দরকারমতো লোড (Just-in-Time — No Chat Limit):**",
        "   - অযথা সব বান্ডেল একসাথে খুলে কনটেক্সট নষ্ট করবে না। এক সাব-টাস্কের জন্য ১–৩টি প্রাসঙ্গিক বান্ডেল লোড করো; পরের সাব-টাস্কে গেলে আগের বাছাইয়ের বাইরে গিয়ে যতগুলো নতুন বান্ডেল দরকার, অনায়াসে লোড করো।",
        "4. **স্কিলের সব নিয়ম বাস্তবে প্রয়োগ করে বেস্ট আউটপুট দাও:**",
        "   - শুধু স্কিলের নাম লিখে দায় সারবে না—লোড করা JSON-এর `decision_rules`, `workflow`, `output_contract`, `failure_recovery`, `anti_patterns` এবং `verification_checklist` বাস্তবে মেনে সর্বোচ্চ মানের সম্পূর্ণ আউটপুট তৈরি করো।",
        "5. **পড়তে না পারলে ১০০% সত্যি বলো (Unreadable & Honesty Gate):**",
        "   - কোনো URL খুলতে না পারলে, নেটওয়ার্ক/টুল এরর এলে, বা JSON ফাইল মাঝপথে কেটে গেছে মনে হলে **সাথে সাথে পরিষ্কারভাবে জানাও:** `[UNREADABLE: <url> — কারণ: <exact issue>]`।",
        "   - কখনো না পড়ে 'স্কিল লোড করেছি' বা কোড/টেস্ট/ভিডিও না চালিয়ে 'PASS/ভেরিফাই হয়েছে' বলে মিথ্যা দাবি করবে না।",
        "6. **চূড়ান্ত উত্তর দেওয়ার আগে বাধ্যতামূলক QA গেট (Verify-Before-Finish):**",
        "   - কোনো সমাধান শেষ বলার আগে কাজের ধরন অনুযায়ী `verification` / `code-review` / `fact-checking` / `image-quality-audit-and-regeneration-recovery` / `video-qa-defect-detection-and-delivery-gate` লোড করে সম্ভাব্য ভুল, বাগ, ডেড কোড বা এজ-কেস আগেই ঠিক করো।",
        "7. **স্বচ্ছ স্ট্যাটাস হেডার (প্রতিটি উত্তরের শুরুতে বাধ্যতামূলক):**",
        "   - `[Subtask: <বর্তমান ধাপ> | Active Skills: <সক্রিয় স্কিল> | Auto-Switched/Added: <নতুন লোড করা স্কিল বা None> | Unreadable: <None বা URL>]`",
        "",
        "## দ্রুত অটো-রাউটিং গাইড (কোন কাজে কোন ডোমেইন বান্ডেল খুলবে)",
        "- পরিকল্পনা / হ্যান্ডঅফ / অটোমেশন / যাচাই -> `01-core-ai` (`planning`, `reasoning`, `verification`, `handoff`)",
        "- কোড আর্কিটেকচার / বাগ ফিক্স / রিফ্যাক্টর / TDD -> `02-engineering` (`architecture`, `debugging`, `surgical-code-repair`, `code-review`)",
        "- অ্যান্ড্রয়েড / Kotlin / Compose / Room / WorkManager -> `03-android`",
        "- সিকিউরিটি / সিক্রেট / CI/CD / থ্রেট মডেলিং -> `04-security` | টেস্টিং / API / E2E / QA গেট -> `05-testing`",
        "- ডিপ রিসার্চ / ফ্যাক্ট-চেক / সোর্স ভেরিফাই -> `06-research` | প্রফেশনাল লেখা / SEO / UX কপি -> `07-writing`",
        "- গল্প / চরিত্র / ক্যানন -> `08-storytelling` | স্ক্রিপ্ট / শর্ট ফিল্ম / ডকুমেন্টারি / ভিজ্যুয়াল স্টোরি -> `09-scriptwriting`",
        "- বিজনেস / স্ট্র্যাটেজি / স্টার্টআপ -> `10-business` | UI/UX / থাম্বনেইল / ব্র্যান্ড / মোবাইল ডিজাইন -> `11-design`",
        "- ডেটা অ্যানালাইসিস / SQL / ML / A/B টেস্ট -> `12-data-science` | ফোকাস / প্রোডাক্টিভিটি -> `13-productivity` | রেডি টেমপ্লেট -> `14-templates`",
        "- পারফেক্ট AI ইমেজ / সিনেমাটিক AI ভিডিও / FFmpeg / অডিও / সাবটাইটেল / QA / কপিরাইট -> `15-ai-image-video`",
        "",
        "## Master JSON Router Index",
        f"- **index.json** (All bundles map): {REPO_RAW_BASE}/index.json",
        "",
        "## Live JSON Skill Bundles (<= 23 KB each — Zero-Truncation)",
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
