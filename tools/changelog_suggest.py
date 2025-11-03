"""CHANGELOG bullet suggester.

Examines staged files (via `git diff --cached --name-only`) and prints
concise Unreleased bullet suggestions to help maintain `docs/CHANGELOG.md`.
Intended as a writing aid, not an enforcer."""
import subprocess

GOV_PREFIXES = (
    'docs/ai/', 'docs/Roadmap.md', 'docs/Overview.md', 'README.md',
)

def staged_files():
    out = subprocess.check_output(['git','diff','--cached','--name-only'], text=True)
    return [l.strip() for l in out.splitlines() if l.strip()]

def main():
    files = staged_files()
    touched = [f for f in files if f.startswith(GOV_PREFIXES)]
    if not touched:
        print('No governance files changed; no suggestions.')
        return
    print('Suggested CHANGELOG bullets (Unreleased):')
    for f in touched:
        if f.endswith('.md'):
            print(f"- Update {f}")
        else:
            print(f"- Tooling change: {f}")

if __name__ == '__main__':
    main()
"""
CHANGELOG bullet suggester.

Examines staged files (via `git diff --cached --name-only`) and prints
concise Unreleased bullet suggestions to help maintain `docs/CHANGELOG.md`.
Intended as a writing aid, not an enforcer.
"""
