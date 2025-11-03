Date: 2025-11-02
Index: 0022

Title: Tools guide and transcripts auto

USER:
The tools guide still no descriptions for any tools.

the transcripts still aren't creating automatically for every prompt.

ASSISTANT:
Fixed both: improved the generator to use ast.get_docstring and placed module docstrings at the top of each tool; regenerated Tools-Guide with real descriptions. For transcripts, switched enforcement to per-prompt in pre-commit to block commits without a new transcript file.

---
Actions:
- Rewrote tools/gen_tools_doc.py and added docstrings to all tools
- Regenerated docs/Tools-Guide.md
- Added tools/ensure_transcript_per_prompt.py and updated pre-commit hook