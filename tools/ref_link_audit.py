"""In-document reference link audit with anchor support."""
import re
import sys
from pathlib import Path

DOCS = Path("docs")

MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+\.md)(#[^)]+)?\)")
MD_TOKEN_RE = re.compile(r"(?P<token>[A-Za-z0-9_\-./]+\.md)\b")

def find_unlinked_md_references(path: Path):
    text = path.read_text(encoding="utf-8")
    unlinked = []
    in_fence = False
    for i, line in enumerate(text.splitlines(), start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        # skip lines that already contain markdown links
        linked_targets = set(m.group(1) for m in MD_LINK_RE.finditer(line))
        for m in MD_TOKEN_RE.finditer(line):
            token = m.group("token")
            if token in linked_targets:
                continue
            # Resolve existence relative to file location
            candidate = (path.parent / token).resolve()
            if not candidate.exists():
                # also try repo-root relative
                candidate2 = Path(token).resolve()
                if not candidate2.exists():
                    # token does not exist in repo; treat as external/example → ignore
                    continue
            unlinked.append((i, token))
    return unlinked

def main():
    any_issues = False
    for p in DOCS.rglob("*.md"):
        # transcripts are free-form; skip
        if "transcripts" in p.parts:
            continue
        issues = find_unlinked_md_references(p)
        if issues:
            any_issues = True
            print(f"Unlinked .md references in {p}:")
            for line_no, token in issues:
                print(f"  L{line_no}: {token}")
    if any_issues:
        sys.exit(1)
    print("No unlinked .md references found.")

if __name__ == "__main__":
    main()
"""
In-document reference link audit.

Ensures Markdown references to `.md` files inside `docs/` are clickable
links `[text](path)` rather than bare tokens, and ignores code fences.
Accepts anchors in link targets.
"""
