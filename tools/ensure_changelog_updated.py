"""Pre-commit enforcement for CHANGELOG updates.

If governance docs are staged, require `docs/CHANGELOG.md` to be staged too.
Warn (non-blocking) if Unreleased bullets exceed ~160 chars."""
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
    try:
        import pathlib
        cl = pathlib.Path('docs/CHANGELOG.md').read_text(encoding='utf-8').splitlines()
        in_unrel = False
        for line in cl:
            if line.startswith('## [Unreleased]'):
                in_unrel = True
                continue
            if in_unrel and line.startswith('## ['):
                break
            if in_unrel and line.strip().startswith('-'):
                if len(line) > 160:
                    print('CHANGELOG bullet too long (>140 chars recommended):', line[:80] + '...', file=sys.stderr)
                    # do not hard fail yet; warn only
    except Exception:
        pass
    return

if __name__ == '__main__':
    main()
"""
Pre-commit enforcement for CHANGELOG updates.

If governance docs are staged, require `docs/CHANGELOG.md` to be staged too.
Warn (non-blocking) if Unreleased bullets exceed ~160 chars to encourage
concise entries.
"""
