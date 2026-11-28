#!/usr/bin/env python3
"""Check every skill: frontmatter, name rules, description length, no secrets or private paths.
Run: python3 scripts/validate_skills.py   (exit code 1 on any problem)
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SECRET_PATTERNS = [
    r"sk_V2_[A-Za-z0-9_]{10,}", r"sk-fish-[A-Za-z0-9_-]{10,}", r"vlk_[A-Za-z0-9_-]{16,}",
    r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"AIza[0-9A-Za-z_-]{30,}",
    r"\b\d{8,10}:[A-Za-z0-9_-]{30,}\b",            # Telegram bot token
    r"\b[0-9a-f]{40}\b",                           # 40-hex API keys
    r"\b\d{6,9}-[0-9a-f]{20,}\b",                  # Pixabay-style keys
    r"C:\\\\?Users\\\\?[A-Za-z]",                  # personal Windows paths
]
problems = []
skills = sorted(ROOT.glob("plugins/*/skills/*/SKILL.md"))
names = set()
for f in skills:
    rel = f.relative_to(ROOT)
    text = f.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        problems.append(f"{rel}: missing YAML frontmatter"); continue
    fm = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
    name, desc = fm.get("name", "").strip('"'), fm.get("description", "").strip('"')
    if name != f.parent.name:
        problems.append(f"{rel}: name '{name}' must equal folder '{f.parent.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        problems.append(f"{rel}: name must be lowercase-hyphenated, max 64 chars")
    if name in names:
        problems.append(f"{rel}: duplicate skill name '{name}'")
    names.add(name)
    if not (20 <= len(desc) <= 200):
        problems.append(f"{rel}: description must be 20-200 chars (claude.ai limit) (is {len(desc)})")
for f in ROOT.rglob("*"):
    if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".py", ".js", ".json", ".html", ".yml", ".txt", ".bat"}:
        t = f.read_text(encoding="utf-8", errors="ignore")
        for p in SECRET_PATTERNS:
            if f.name != "validate_skills.py" and re.search(p, t):
                problems.append(f"{f.relative_to(ROOT)}: looks like a secret or private path ({p})")
print(f"{len(skills)} skills checked")
for p in problems:
    print("ERROR", p)
sys.exit(1 if problems else 0)
