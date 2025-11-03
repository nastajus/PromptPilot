import argparse
import filecmp
import shutil
from pathlib import Path

DEFAULT_INCLUDE = [
    "docs/ai",
    "docs/Working-Agreements.md",
    "docs/Runbook.md",
    "docs/ai/Sources.md",
    "tools",
]

DEFAULT_EXCLUDE = [
    "docs/transcripts",
    "docs/CHANGELOG.md",
    "docs/Roadmap.md",
]

def should_copy(path: Path, repo_root: Path, include_list, exclude_list):
    rel = path.relative_to(repo_root).as_posix()
    for ex in exclude_list:
        if rel == ex or rel.startswith(ex + "/"):
            return False
    for inc in include_list:
        if rel == inc or rel.startswith(inc + "/"):
            return True
    return False

def collect_files(src_root: Path, include_list, exclude_list):
    files = []
    for p in src_root.rglob('*'):
        if p.is_file() and should_copy(p, src_root, include_list, exclude_list):
            files.append(p)
    return files

def main():
    parser = argparse.ArgumentParser(description="Sync PromptPilot framework into app/framework instance")
    parser.add_argument("source", help="Path to PromptPilot repo root")
    parser.add_argument("target", help="Path to app/framework instance directory")
    parser.add_argument("--apply", action="store_true", help="Apply changes (default is dry-run)")
    args = parser.parse_args()

    src = Path(args.source).resolve()
    dst = Path(args.target).resolve()
    include = DEFAULT_INCLUDE
    exclude = DEFAULT_EXCLUDE

    files = collect_files(src, include, exclude)
    changes = []
    for f in files:
        rel = f.relative_to(src)
        tgt = dst / rel
        if not tgt.exists():
            changes.append(("ADD", rel))
        else:
            try:
                same = filecmp.cmp(str(f), str(tgt), shallow=False)
            except Exception:
                same = False
            if not same:
                changes.append(("MOD", rel))

    print("Planned changes:")
    for kind, rel in changes:
        print(f" - {kind}: {rel}")

    if not args.apply:
        print("\nDry-run complete. Re-run with --apply to copy files.")
        return

    for kind, rel in changes:
        src_path = src / rel
        dst_path = dst / rel
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dst_path)
    print("\nApply complete.")

if __name__ == "__main__":
    main()
"""
Sync PromptPilot into an app's vendored instance (`app/framework/`).

Copies selected files from this repo into a target instance with `--apply`
or prints planned changes in dry-run mode. Used when not using git subtree.
"""
