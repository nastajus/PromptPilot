import subprocess
import sys
"""Suggest a PAPR stub for governance-impacting changes (staged files)."""
from pathlib import Path

TEMPLATE = """
### PADR-XXX: <short title>
Status: Proposed
Context: <what changed and why; files affected: {files}>
Decision: <what is being decided>
Consequences: <trade-offs/impact>

""".strip()

TRIGGERS = (
    'docs/ai/Agent-Contract.md',
    'docs/ai/Playbooks.md',
    'docs/ai/Working-Agreements.md',
    'docs/ai/Policy-Handbook.md',
    'docs/ai/Upgrades.md',
    'docs/ai/Architecture.md',
    'docs/ai/Runbook.md',
    'docs/File-Structure.md',
    'docs/Integration-Guide.md',
)

def staged_files():
    out = subprocess.check_output(['git','diff','--cached','--name-only'], text=True)
    return [l.strip() for l in out.splitlines() if l.strip()]

def main():
    files = [f for f in staged_files() if f in TRIGGERS]
    if not files:
        print('No PADR triggers detected in staged changes.')
        return
    print(TEMPLATE.format(files=", ".join(files)))

if __name__ == '__main__':
    main()
"""
Suggest a PAPR stub for governance-impacting changes.

Inspects staged files for changes to governance triggers and prints a
template stub to append into `docs/ai/records/Architecture.md`.
"""
