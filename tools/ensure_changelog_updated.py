import subprocess
import sys

def staged_files():
    out = subprocess.check_output(['git','diff','--cached','--name-only'], text=True)
    return [l.strip() for l in out.splitlines() if l.strip()]

def main():
    files = staged_files()
    needs = any(f.startswith('docs/ai/') or f in ('docs/Roadmap.md','docs/Overview.md','README.md') for f in files)
    if not needs:
        return
    if 'docs/CHANGELOG.md' not in files:
        print('CHANGELOG check: docs/CHANGELOG.md not staged but governance docs changed.', file=sys.stderr)
        sys.exit(1)
    # Basic concision check: added lines under [Unreleased] should be bullets <= 140 chars
    # Leave strict parsing to future improvements
    return

if __name__ == '__main__':
    main()

