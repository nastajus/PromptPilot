# Runbook

## Common Tasks
- Update docs: edit files under `docs/`
- Log exchanges: add a new file in `docs/transcripts/`
- Export transcripts to DOCX: see below

## Transcript → DOCX (optional)
Requires Python 3.10+ and `python-docx`.

```
pip install python-docx
python tools/export_transcripts.py docs/transcripts out/transcripts-docx
```

Each transcript file should alternate `USER:` / `ASSISTANT:` blocks.

## Link Audit
Check that all `docs/*.md` files (excluding transcripts) are linked from [README](../README.md):

```
python tools/link_audit.py
```
