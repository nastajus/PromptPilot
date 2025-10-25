# Transcripts

Single source of truth for prompts and replies. Each file captures one prompt→response cycle (or a short thread) in alternating, verbatim blocks.

## Naming
- `NNNN-YYYY-MM-DD-slug.md` (4-digit counter, today’s date, short slug)
- Always use the current date for the file being created.

## Format
```
USER:
<verbatim user message>

ASSISTANT:
<verbatim assistant reply>

---
Actions (optional):
- Summarize concrete steps/commits/commands executed
```

Rules
- Labels must be uppercase: `USER:` and `ASSISTANT:` on their own lines.
- Assistant must append its full reply verbatim. Do not summarize.
- Add an optional "Actions" section to list low-level actions taken.

Tip: Use the exporter to generate right/left aligned DOCX for easier reading.
