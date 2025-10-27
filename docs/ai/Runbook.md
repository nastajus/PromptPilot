# Runbook

## Common Tasks
- Update docs: edit files under docs/
- Log exchanges: add a new file in docs/transcripts/
- Export transcripts to DOCX: see below

## Transcript to DOCX (optional)
Requires Python 3.10+ and python-docx.

`
pip install python-docx
python tools/export_transcripts.py docs/transcripts out/transcripts-docx
`

Each transcript file should alternate USER: / ASSISTANT: blocks.

## Link Audits
Ensure in-doc references are proper links:

`
python tools/ref_link_audit.py
`

Optionally, check curated README coverage:

`
python tools/link_audit.py
`

## Git Hooks
Enable the pre-commit hook for link audits:

`
git config core.hooksPath .githooks
`

Transcript pre-commit enforcement is intentionally disabled by policy (see Policy Handbook). Update policy if you want to enable it later.
