# Tools Guide

List of helper scripts under `tools/`.

- `agent_state.py` — Agent State toggles manager.

Reads/writes `docs/ai/policy/agent_state.json` and prints or updates
toggle values that control assistant behaviors (e.g., auto_propose_roadmap,
transcript enforcement, status printing).
- `changelog_suggest.py` — No description available.
- `ensure_changelog_updated.py` — No description available.
- `ensure_transcript_per_prompt.py` — No description available.
- `ensure_transcript_today.py` — No description available.
- `export_transcripts.py` — No description available.
- `gen_tools_doc.py` — No description available.
- `link_audit.py` — No description available.
- `next_transcript_name.py` — No description available.
- `normalize_transcript_dates.py` — Normalize transcript filenames' dates based on file modification date.

Renames docs/transcripts/NNNN-YYYY-MM-DD-slug.md to use the file's local
modification date (YYYY-MM-DD). Updates references across docs/ accordingly.
Use --min-index to limit renames to indices >= value.
- `ref_link_audit.py` — No description available.
- `roadmap_done_date.py` — No description available.
- `roadmap_ingest.py` — No description available.
- `roadmap_propose_and_apply.py` — No description available.
- `roadmap_rewrite_links.py` — No description available.
- `roadmap_validate_sources.py` — No description available.
- `sanitize_md.py` — No description available.
- `scaffold_app.py` — No description available.
- `suggest_padr.py` — No description available.
- `sync_instance.py` — No description available.
