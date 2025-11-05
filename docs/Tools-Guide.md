# Tools Guide

Human-facing reference for scripts in `tools/`. Each item links directly to the source file.

## [add_learning.py](../tools/add_learning.py)

No description available.

## [agent_state.py](../tools/agent_state.py)

Agent State toggles manager.

Reads/writes `docs/ai/policy/agent_state.json` and prints or updates
toggle values that control assistant behaviors (e.g., auto_propose_roadmap,
transcript enforcement, status printing).

## [changelog_auto_append.py](../tools/changelog_auto_append.py)

Auto-append concise Unreleased bullets to docs/CHANGELOG.md based on staged files.

Heuristics (non-exhaustive):
 - If tools/*transcripts* or docs/transcripts/* staged: add a Transcripts bullet
 - If tools/gen_tools_doc.py or docs/Tools-Guide.md staged: add a Tools-Guide bullet
 - If docs/ai/policy/* or docs/ai/records/* staged: add a Policy/Records bullet

Runs before the enforcer so that CHANGELOG is staged automatically.

## [changelog_suggest.py](../tools/changelog_suggest.py)

CHANGELOG bullet suggester.

Examines staged files (via `git diff --cached --name-only`) and prints
concise Unreleased bullet suggestions to help maintain `docs/CHANGELOG.md`.
Intended as a writing aid, not an enforcer.

## [ensure_changelog_updated.py](../tools/ensure_changelog_updated.py)

Pre-commit enforcement for CHANGELOG updates.

If governance docs are staged, require `docs/CHANGELOG.md` to be staged too.
Warn (non-blocking) if Unreleased bullets exceed ~160 chars.

## [ensure_transcript_per_prompt.py](../tools/ensure_transcript_per_prompt.py)

Pre-commit enforcement: one prompt ? one transcript file.

Ensures that each commit adds at least one new file under `docs/transcripts/`.
Prevents accidental loss of prompt history by blocking commits with no
new transcript files.

## [ensure_transcript_sections.py](../tools/ensure_transcript_sections.py)

Ensure transcript files include required sections.

Required level-3 sections:
- ### Prompt Summary
- ### Actions Summary
- ### User Prompt (verbatim)

If missing, append placeholders to the end of the file so authors can fill in.

## [ensure_transcript_today.py](../tools/ensure_transcript_today.py)

Legacy pre-commit check: transcript for today's date (superseded).

Superseded by `ensure_transcript_per_prompt.py`; kept for reference and
for users preferring a date-based safeguard.

## [export_transcripts.py](../tools/export_transcripts.py)

Transcript exporter to DOCX with left/right alignment.

Reads transcript Markdown files (alternating USER/ASSISTANT blocks) and
writes .docx files with role-aligned paragraphs for easier reading.

## [fix_transcript_double_date.py](../tools/fix_transcript_double_date.py)

Fix transcript filenames that include an accidental extra "-10-27-" segment
in the slug (e.g., 0019-2025-11-02-10-27-auto-propose.md -> 0019-2025-11-02-auto-propose.md).

Also updates references across docs/ to the new path.

## [gen_tools_doc.py](../tools/gen_tools_doc.py)

No description available.

## [gen_transcripts_index.py](../tools/gen_transcripts_index.py)

Generate docs/transcripts/0000-INDEX.md grouped by date with index-only links.

Each date section lists items as: - [NNNN](transcripts/NNNN-YYYY-MM-DD-slug.md) — slug

## [link_audit.py](../tools/link_audit.py)

Curated README link audit.

Reports `docs/*.md` (excluding transcripts) that are not linked from
README's File Map. Helps keep top-level navigation curated yet consistent.

## [mentions_util.py](../tools/mentions_util.py)

Mentions policy utilities shared by tools.

Currently supports policy keys in agent_state.json:
- keep_first_and_last_3: always keep the first mention and the last up to 3.

## [next_transcript_name.py](../tools/next_transcript_name.py)

Suggest the next transcript filename for today (timezone-aware).

Prefers timezone from Agent State (docs/ai/policy/agent_state.json -> timezone),
then PROMPTPILOT_TZ, then local time.

## [normalize_transcript_dates.py](../tools/normalize_transcript_dates.py)

Normalize transcript filenames' dates based on file modification date
interpreted in the configured timezone.

Reads timezone from Agent State (docs/ai/policy/agent_state.json -> timezone),
falling back to PROMPTPILOT_TZ, then local time. Renames
docs/transcripts/NNNN-YYYY-MM-DD-slug.md to use the computed date and updates
references across docs/. Use --min-index to limit renames to indices >= value.

## [ref_link_audit.py](../tools/ref_link_audit.py)

In-document reference link audit with anchor support.

## [roadmap_done_date.py](../tools/roadmap_done_date.py)

Append missing `(YYYY-MM-DD)` dates to Done items in docs/Roadmap.md.

## [roadmap_ingest.py](../tools/roadmap_ingest.py)

No description available.

## [roadmap_propose_and_apply.py](../tools/roadmap_propose_and_apply.py)

Roadmap proposer/apply helper.

Inserts a single list item into a named section (Now/Next/Later/Done) in
`docs/Roadmap.md` with an index-only transcript link label `[000x]`.
Usage: `python tools/roadmap_propose_and_apply.py --section Next --title '...'
--transcript transcripts/NNNN-YYYY-MM-DD-slug.md --apply`

## [roadmap_rewrite_links.py](../tools/roadmap_rewrite_links.py)

No description available.

## [roadmap_validate_sources.py](../tools/roadmap_validate_sources.py)

Validate that each Roadmap item has a transcript link.

Accepts index-only labels like `[0001](transcripts/0001-...)` and does not
require the old `[src: ...]` format.

## [sanitize_md.py](../tools/sanitize_md.py)

Normalize problematic Unicode punctuation in Markdown files.

## [scaffold_app.py](../tools/scaffold_app.py)

Scaffold a minimal app skeleton (app/index.html).

## [suggest_padr.py](../tools/suggest_padr.py)

Suggest a PAPR stub for governance-impacting changes (staged files).

## [sync_instance.py](../tools/sync_instance.py)

No description available.

## [transcript_presend.py](../tools/transcript_presend.py)

Pre-send transcript helper (CLI wrapper).

Creates a 'pending' transcript immediately on send, and can 'finalize' it
after the assistant replies.

Usage:
  # Create a pending transcript with a title/summary
  python tools/transcript_presend.py pending --title "..." --summary "..."

  # Finalize a transcript by index (and optionally append assistant text)
  python tools/transcript_presend.py finalize --index 0035 [--append path/to/assistant.txt]

Notes:
- This is a convenience for local workflows; it does not integrate into the
  chat client automatically. Use it in your terminal or script wrapper.

## [transcripts_add_headers.py](../tools/transcripts_add_headers.py)

Backfill and enforce a minimal header for transcripts.

Adds (if missing) at the very top of each transcript:

  Date: YYYY-MM-DD
  Index: NNNN
  Title: <derived from filename slug>

The date and index are derived from the filename `NNNN-YYYY-MM-DD-...md`.
Existing content is preserved below a blank line.

## [validate_transcript_dates.py](../tools/validate_transcript_dates.py)

Validate that transcript filename dates match header dates (if present).

For each docs/transcripts/NNNN-YYYY-MM-DD-*.md, this checks the first ~30 lines
for a header date like one of:
  - Date: YYYY-MM-DD
  - DATE: YYYY-MM-DD
  - Timestamp: YYYY-MM-DD ...

If a header date is present and the filename's YYYY-MM-DD differs, prints an
error and returns non-zero. If no header date is present, the file is skipped
without error (opt-in behavior to avoid blocking older transcripts).

