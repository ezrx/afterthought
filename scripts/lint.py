#!/usr/bin/env python3
"""Vault health check. No dependencies. Usage: python3 scripts/lint.py [vault_path]"""
import re, sys, difflib
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
SKIP = {".obsidian", ".git", ".trash", "scripts", "docs"}
AI_DIRS = ("10 Sessions", "20 Ideas", "30 Projects", "40 Topics", "50 Recaps")
IDEA_STATUS = {"raw", "simmering", "validated", "project", "dropped", "sleeping"}

notes = [p for p in root.rglob("*.md") if not SKIP & set(p.relative_to(root).parts)]
names = {p.stem.lower() for p in notes}
aliases, problems = {}, []

def fm(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    return {k: v.strip().strip("\"'") for k, v in re.findall(r"^(\w+):[ \t]*(.*)$", m.group(1), re.M)} if m else None

for p in notes:
    rel = p.relative_to(root).as_posix()
    text = p.read_text(encoding="utf-8", errors="replace")
    meta = fm(text)
    if rel.startswith(AI_DIRS):
        if meta is None:
            problems.append(f"no frontmatter: {rel}")
        elif "source" not in meta:
            problems.append(f"missing 'source': {rel}")
    if rel.startswith("20 Ideas") and meta:
        st = meta.get("status", "").strip()
        if st not in IDEA_STATUS:
            problems.append(f"unknown idea status '{st}': {rel}")
    if meta:
        for a in re.findall(r"[^,\[\]]+", meta.get("aliases", "")):
            a = a.strip().strip("\"'")
            if a:
                aliases[a.lower()] = p.stem
    if "/" not in rel or rel.startswith(("_System/Templates", "_System/Setup", "_System/Prompts", "_System/AI Log", "99 Archive")):
        continue  # docs, templates and prompts contain placeholder links
    for link in re.findall(r"\[\[([^\]|#]+)", text):
        target = link.strip().split("/")[-1].lower()
        if target and target != "..." and target not in names:
            problems.append(f"broken link [[{link}]] in {rel}")

# aliases count as valid link targets
problems = [x for x in problems if not (x.startswith("broken link") and
            re.search(r"\[\[([^\]]+)\]\]", x).group(1).split("/")[-1].lower() in aliases)]

ideas = sorted(p.stem for p in notes if p.relative_to(root).as_posix().startswith("20 Ideas"))
for i, a in enumerate(ideas):
    for b in ideas[i + 1:]:
        if difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio() > 0.8:
            problems.append(f"possible duplicate ideas: '{a}' / '{b}'")

inbox = [p for p in (root / "00 Inbox").glob("*.md")] if (root / "00 Inbox").exists() else []
if inbox:
    problems.append(f"{len(inbox)} unprocessed file(s) in 00 Inbox")

index = root / "_System" / "Index.md"
if index.exists():
    itext = index.read_text(encoding="utf-8").lower()
    for s in ideas:
        if f"[[{s.lower()}]]" not in itext:
            problems.append(f"idea missing from Index.md: {s}")

print("\n".join(f"- {x}" for x in problems) if problems else "Vault OK")
print(f"\nChecked {len(notes)} notes.")
sys.exit(1 if problems else 0)
