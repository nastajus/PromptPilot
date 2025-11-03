import sys
from pathlib import Path
"""Curated README link audit.

Reports `docs/*.md` (excluding transcripts) that are not linked from
README's File Map. Helps keep top-level navigation curated yet consistent."""
import re

DOCS_ROOT = Path("docs")
EXCLUDES = {
    "docs/transcripts",
}

def md_files():
    for p in DOCS_ROOT.rglob("*.md"):
        rel = p.as_posix()
        if any(rel.startswith(ex) for ex in EXCLUDES):
            continue
        yield rel

def readme_links():
    readme = Path("README.md").read_text(encoding="utf-8")
    # capture markdown links like [text](path)
    paths = set(m.group(1) for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", readme))
    # filter to docs/*.md only
    return {p for p in paths if p.startswith("docs/") and p.endswith(".md")}

def main():
    docs = set(md_files())
    links = readme_links()
    missing = docs - links
    if missing:
        print("Unlinked docs in README.md:")
        for m in sorted(missing):
            print(f" - {m}")
        sys.exit(1)
    print("All docs are linked in README.md.")

if __name__ == "__main__":
    main()
"""
Curated README link audit.

Reports `docs/*.md` (excluding transcripts) that are not linked from
README's File Map. Helps keep top-level navigation curated yet consistent.
"""
