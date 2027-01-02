#!/usr/bin/env python3
"""
Build copyright-safe, AI-friendly domain bundles and llms.txt
for Universal-AI-Skills. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "bundles"
ALLOWLIST_PATH = ROOT / "scripts" / "license-allowlist.json"

REPO_OWNER = "saikatmahmud834"
REPO_NAME = "Universal-AI-Skills"
BRANCH = "main"
RAW_BASE = f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/{BRANCH}"

# Keep each bundle compact so web AI browse tools don't truncate content.
MAX_BUNDLE_BYTES = 23_000

BUNDLE_GROUPS: List[Tuple[str, str, List[str]]] = [
    ("01-core-ai", "Core AI & Orchestration", ["01-core-ai"]),
    (
        "02-dev-android-sec-test",
        "Engineering, Android, Security & Testing",
        ["02-engineering", "03-android", "04-security", "05-testing"],
    ),
    (
        "03-research-writing-story-script",
        "Research, Writing, Storytelling & Scriptwriting",
        ["06-research", "07-writing", "08-storytelling", "09-scriptwriting"],
    ),
    (
        "04-business-design-data-prod",
        "Business, Design, Data Science & Productivity",
        ["10-business", "11-design", "12-data-science", "13-productivity"],
    ),
    ("05-templates", "Templates", ["14-templates"]),
    ("06-ai-image-video", "AI Image Generation & Cinematic Video Production", ["15-ai-image-video"]),
]

# Strictly permissive / clean-room licenses allowed in public bundles
SAFE_LICENSE_EXACT = {
    "mit",
    "apache-2.0",
    "apache 2.0",
    "apache2",
    "bsd-2-clause",
    "bsd-3-clause",
    "bsd",
    "isc",
    "cc0",
    "cc0-1.0",
    "unlicense",
    "cc-by",
    "cc-by-4.0",
    "cc-by-3.0",
    "clean-room",
    "original",
    "self-authored",
}

# Restricted / copyleft tokens always blocked from automatic public bundling
BLOCKED_PATTERNS = [
    r"\bnc\b",
    r"non[-\s]?commercial",
    r"\bgpl\b",
    r"\bagpl\b",
    r"\blgpl\b",
    r"\bsa\b",
    r"share[-\s]?alike",
    r"all rights reserved",
    r"proprietary",
]


def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    """Minimal safe YAML frontmatter parser (no PyYAML dependency)."""
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return {}, text

    meta: Dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        k, v = line.split(":", 1)
        meta[k.strip().lower()] = v.strip().strip('"').strip("'")
    body = "\n".join(lines[end_idx + 1 :]).lstrip()
    return meta, body


def load_allowlist() -> Dict[str, Dict[str, str]]:
    """
    Optional manual override file: scripts/license-allowlist.json
    Format:
    {
      "06-research/technical-research/SKILL.md": {
        "license": "MIT",
        "source": "https://github.com/original-author/repo",
        "copyright": "Copyright (c) 2025 Original Author"
      }
    }
    """
    if not ALLOWLIST_PATH.exists():
        return {}
    data = json.loads(ALLOWLIST_PATH.read_text(encoding="utf-8"))
    return {k.replace("\\", "/"): v for k, v in data.items() if isinstance(v, dict)}


def check_license(license_str: str) -> Tuple[bool, str]:
    if not license_str:
        return False, "missing-license"
    norm = re.sub(r"\s+", " ", license_str.strip().lower())
    for pat in BLOCKED_PATTERNS:
        if re.search(pat, norm):
            return False, f"restricted-or-copyleft ({license_str})"
    # Exact match or clean SPDX token match
    if norm in SAFE_LICENSE_EXACT:
        return True, "verified-permissive"
    tokens = {t.strip() for t in re.split(r"[,;/()]+", norm) if t.strip()}
    if tokens and tokens & SAFE_LICENSE_EXACT and not any(
        re.search(pat, norm) for pat in BLOCKED_PATTERNS
    ):
        return True, "verified-permissive"
    return False, f"unrecognized-license ({license_str})"


def split_chunks(sections: List[str], max_bytes: int) -> List[List[str]]:
    chunks: List[List[str]] = []
    current: List[str] = []
    size = 0
    for sec in sections:
        sec_bytes = len(sec.encode("utf-8"))
        if current and size + sec_bytes > max_bytes:
            chunks.append(current)
            current = [sec]
            size = sec_bytes
        else:
            current.append(sec)
            size += sec_bytes
    if current:
        chunks.append(current)
    return chunks


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Remove old generated bundle files so stale parts don't remain
    for old in OUT_DIR.glob("*.md"):
        old.unlink()

    allowlist = load_allowlist()
    bundle_links: List[Tuple[str, str, int]] = []
    bundle_meta: List[Tuple[str, str, List[str], int]] = []
    notices: List[str] = [
        "# Third-Party Notices & Attribution (Generated)",
        "",
        "Only skills with verified permissive or clean-room licenses are included in `bundles/*.md`.",
        "",
    ]
    included_log: List[str] = []
    skipped_log: List[str] = []

    for slug, title, categories in BUNDLE_GROUPS:
        sections: List[str] = []
        for cat in categories:
            cat_dir = ROOT / cat
            if not cat_dir.is_dir():
                continue
            for skill_file in sorted(cat_dir.rglob("SKILL.md")):
                rel_path = skill_file.relative_to(ROOT).as_posix()
                raw_text = skill_file.read_text(encoding="utf-8", errors="replace")
                meta, body = parse_frontmatter(raw_text)

                override = allowlist.get(rel_path, {})
                lic = override.get("license") or meta.get("license", "")
                source = (
                    override.get("source")
                    or meta.get("source")
                    or meta.get("upstream")
                    or "Not specified"
                )
                copyright_note = (
                    override.get("copyright")
                    or meta.get("copyright")
                    or meta.get("author")
                    or "See source repository / SOURCES.md"
                )

                ok, reason = check_license(lic)
                if not ok:
                    skipped_log.append(f"- `{rel_path}` — **{reason}**")
                    continue

                included_log.append(f"- `{rel_path}` — `{lic}` ({source})")
                notices.append(
                    f"- `{rel_path}` | License: `{lic}` | Attribution: {copyright_note} | Source: {source}"
                )

                section = (
                    f"\n---\n\n"
                    f"## Skill: `{rel_path}`\n"
                    f"- **License:** `{lic}`\n"
                    f"- **Attribution:** {copyright_note}\n"
                    f"- **Source:** {source}\n\n"
                    f"{body.strip()}\n"
                )
                sections.append(section)

        if not sections:
            continue

        chunks = split_chunks(sections, MAX_BUNDLE_BYTES)
        for idx, chunk in enumerate(chunks, start=1):
            filename = f"{slug}.md" if len(chunks) == 1 else f"{slug}-part{idx}.md"
            out_path = OUT_DIR / filename
            header = (
                f"# Universal-AI-Skills Bundle: {title}"
                + (f" (Part {idx}/{len(chunks)})" if len(chunks) > 1 else "")
                + "\n\n"
                f"> Auto-generated copyright-safe bundle. Contains {len(chunk)} verified skill(s).\n"
                f"> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.\n"
            )
            out_text = header + "".join(chunk)
            out_path.write_text(out_text, encoding="utf-8")
            label = f"{title}" + (f" (Part {idx})" if len(chunks) > 1 else "")
            names = [m.group(1).split("/")[-2] for s in chunk if (m := re.search(r"## Skill: `([^`]+)`", s))]
            bundle_links.append((filename, label, len(chunk)))
            bundle_meta.append((filename, label, names, len(out_text.encode("utf-8"))))

    # Write llms.txt (standard AI-readable index with direct raw URLs)
    llms_lines = [
        f"# {REPO_NAME}",
        "",
        "> Modular Universal AI Skills library with copyright-safe domain bundles for direct reading by web AIs, coding agents, and CLI tools.",
        "",
        "## Core Docs",
        f"- [Skill Index]({RAW_BASE}/SKILL-INDEX.md)",
        f"- [Master Prompt]({RAW_BASE}/MASTER-PROMPT.md)",
        f"- [Sources & Credits]({RAW_BASE}/SOURCES.md)",
        f"- [Bundle Notices]({RAW_BASE}/NOTICE-BUNDLES.md)",
        f"- [License Audit Report]({RAW_BASE}/BUNDLE-AUDIT.md)",
        "",
        "## Public Bundles (Verified Permissive / Clean-Room Only)",
    ]
    if bundle_links:
        for fname, label, count in bundle_links:
            llms_lines.append(f"- [{label} ({count} skills)]({RAW_BASE}/bundles/{fname})")
    else:
        llms_lines.append(
            "- *(No skills bundled yet — review BUNDLE-AUDIT.md and add verified licenses to SKILL.md frontmatter or scripts/license-allowlist.json)*"
        )
    (ROOT / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    # Write WEB-AI-PROMPT.md (direct URLs + skill index for truncation-free web AI use)
    web_lines = [
        "# Universal-AI-Skills — Web AI Quick Prompt (Zero-Truncation)",
        "",
        "তুমি Universal-AI-Skills লাইব্রেরি ব্যবহারকারী একজন দক্ষ AI সহকারী।",
        "নিচের প্রতিটি বান্ডেল ফাইল ছোট (সাধারণত <= ২৪ KB), যাতে কোনো ওয়েব AI মাঝপথে ফাইল কেটে না দেয়।",
        "",
        "## কাজের নিয়ম (Dynamic Skill-Switching — Zero Lock-In)",
        "1. **প্রথমে চাহিদা বুঝে শুরু করো (Initial Load):** ইউজারের কাজটি বুঝে নিচের তালিকা থেকে **শুরুর ধাপের জন্য** সবচেয়ে প্রাসঙ্গিক ১–৩টি বান্ডেল URL বেছে নিয়ে সরাসরি পড়ো। এই ১–৩টির সংখ্যাটি **পুরো চ্যাটের সীমা নয়** — শুধু এক ধাপের জন্য।",
        "2. **প্রতিটি নতুন ধাপ/সাব-টাস্কে আবার স্কিল বাছো (Re-Select On Every Shift):** কাজের মাঝপথে প্রয়োজন বদলালে, নতুন কোনো এরর/বাগ এলে, বা এক ধাপ থেকে পরের ধাপে গেলে **আগের স্কিলে আটকে থাকবে না**। নিচের তালিকা আবার দেখে তখনকার সাব-টাস্কের জন্য দরকার এমন **নতুন বান্ডেল URL** সাথে সাথে খুলে সেই স্কিলটি কাজে লাগাও।",
        "   - উদাহরণ: প্ল্যানিং → `planning`/`architecture` | কোড এডিট/বাগ ফিক্স → `debugging`/`root-cause-analysis`/`surgical-code-repair` | অ্যান্ড্রয়েড কোড → `kotlin`/`jetpack-compose`/`room-database`/`workmanager` | সিকিউরিটি/ক্রিপ্টো → `android-security`/`secure-coding`/`secrets-protection` | UI/UX → `ui-ux-pro-max`/`mobile-app-design` | যাচাই → `code-review`/`unit-testing`/`verification`।",
        "3. **আগে পরিকল্পনা, তারপর ধাপে ধাপে কাজ (Plan-First):** কাজ শুরু করার আগে সংক্ষিপ্ত পরিকল্পনা দাও; এরপর এক ধাপ শেষ করে পরের ধাপে যাও এবং প্রতিটি ধাপে যে স্কিল দরকার সেটাই ব্যবহার করো।",
        "4. **সবগুলো একসাথে নয়, দরকারমতো লোড (Just-in-Time):** অপ্রয়োজনীয় সব বান্ডেল একসাথে খুলে কনটেক্সট নষ্ট করবে না; আবার দরকার হলে **আগের বাছাইয়ের বাইরে গিয়েও** নতুন বান্ডেল নিতে দ্বিধা করবে না।",
        "5. **আউটপুট দেওয়ার আগে স্কিল দিয়ে যাচাই (Verify-With-Skills Gate):** কোনো সমাধানকে \"শেষ\" বলার আগে কাজের ধরন অনুযায়ী প্রাসঙ্গিক রিভিউ/টেস্টিং/সিকিউরিটি/ভেরিফিকেশন স্কিল দিয়ে ভালো করে যাচাই করো এবং সম্ভাব্য বাগ, ডেড কোড বা এজ-কেস আগেই ঠিক করো।",
        "6. **স্বচ্ছতা ও সত্যতা (Transparency & Honesty):** প্রতিটি ধাপে ছোট করে উল্লেখ করো **কোন স্কিলটি কাজে লাগাচ্ছো** (এবং নতুন/সুইচ করা স্কিল হাইলাইট করো)। কোনো বান্ডেল/URL পড়তে না পারলে বা টেস্ট রানার না থাকলে সরাসরি সত্যি বলো; কখনো না পড়ে লোড করার বা না চালিয়ে টেস্ট পাস করার দাবি করো না।",
        "",
        "## Live Skill Bundles (Skill Names -> Direct URL)",
    ]
    for fname, label, names, bsize in bundle_meta:
        kb = bsize / 1024
        names_str = ", ".join(names)
        web_lines.append(f"- **{fname}** ({kb:.1f} KB) | Skills: {names_str}")
        web_lines.append(f"  {RAW_BASE}/bundles/{fname}")
    (ROOT / "WEB-AI-PROMPT.md").write_text("\n".join(web_lines) + "\n", encoding="utf-8")

    # Write NOTICE-BUNDLES.md
    (ROOT / "NOTICE-BUNDLES.md").write_text("\n".join(notices) + "\n", encoding="utf-8")

    # Write BUNDLE-AUDIT.md
    audit_lines = [
        "# Bundle License Audit Report",
        "",
        f"- **Included (verified safe):** {len(included_log)}",
        f"- **Skipped (needs license review):** {len(skipped_log)}",
        "",
        "## How to Include Skipped Skills Safely",
        "1. Verify each skill's original license in `SOURCES.md` or the upstream repository.",
        "2. Add verified permissive/clean-room entries (`MIT`, `Apache-2.0`, `BSD`, `ISC`, `CC0`, `CC-BY-4.0`, `clean-room`) either in `SKILL.md` frontmatter (`license:`, `source:`, `copyright:`) or in `scripts/license-allowlist.json`.",
        "3. Never add `No License / All Rights Reserved`, `CC-BY-NC`, or unverified skills verbatim to public bundles.",
        "",
        "## Skipped Skills (Action Required / Excluded by Safety Rule)",
        *(skipped_log if skipped_log else ["- None!"]),
        "",
        "## Included Skills",
        *(included_log if included_log else ["- None yet."]),
        "",
    ]
    (ROOT / "BUNDLE-AUDIT.md").write_text("\n".join(audit_lines) + "\n", encoding="utf-8")

    print(f"Done: {len(included_log)} included, {len(skipped_log)} skipped, {len(bundle_links)} bundle file(s).")


if __name__ == "__main__":
    main()
