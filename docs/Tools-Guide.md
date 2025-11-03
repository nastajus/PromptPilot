# Tools Guide

List of helper scripts under `tools/`.

- `agent_state.py` — Agent State toggles manager.

Reads/writes `docs/ai/policy/agent_state.json` and prints or updates
toggle values that control assistant behaviors (e.g., auto_propose_roadmap,
transcript enforcement, status printing).
- `changelog_suggest.py` — CHANGELOG bullet suggester.

Examines staged files (via `git diff --cached --name-only`) and prints
concise Unreleased bullet suggestions to help maintain `docs/CHANGELOG.md`.
Intended as a writing aid, not an enforcer.
- `ensure_changelog_updated.py` — Pre-commit enforcement for CHANGELOG updates.

If governance docs are staged, require `docs/CHANGELOG.md` to be staged too.
Warn (non-blocking) if Unreleased bullets exceed ~160 chars.
- `ensure_transcript_per_prompt.py` — Pre-commit enforcement: one prompt → one transcript file.
- `ensure_transcript_today.py` — Legacy pre-commit check: transcript for today's date (superseded).
- `export_transcripts.py` — Transcript exporter to DOCX with left/right alignment.

Reads transcript Markdown files (alternating USER/ASSISTANT blocks) and
writes .docx files with role-aligned paragraphs for easier reading.
- `gen_tools_doc.py` — No description available.
- `link_audit.py` — No description available.
- `next_transcript_name.py` — Suggest the next transcript filename for today (timezone-aware).
- `normalize_transcript_dates.py` — Normalize transcript filenames' dates based on file modification date.

Renames docs/transcripts/NNNN-YYYY-MM-DD-slug.md to use the file's local
modification date (YYYY-MM-DD). Updates references across docs/ accordingly.
Use --min-index to limit renames to indices >= value.
- `ref_link_audit.py` — In-document reference link audit with anchor support.
- `roadmap_done_date.py` — Append missing `(YYYY-MM-DD)` dates to Done items in docs/Roadmap.md.
- `roadmap_ingest.py` — No description available.
- `roadmap_propose_and_apply.py` — No description available.
- `roadmap_rewrite_links.py` — No description available.
- `roadmap_validate_sources.py` — Validate that each Roadmap item has a transcript link.
- `sanitize_md.py` — Normalize problematic Unicode punctuation in Markdown files.
- `scaffold_app.py` — No description available.
- `suggest_padr.py` — No description available.
- `sync_instance.py` — No description available.
