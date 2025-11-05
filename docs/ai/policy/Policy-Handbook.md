# Policy Handbook

Single home for PromptPilot operational policies. Agent-Contract defines scope and precedence; this handbook defines the operating rules.

## Transcripts
- Log every prompt and assistant response verbatim in `docs/transcripts/` as alternating `USER:` / `ASSISTANT:` blocks.
- Per-prompt files: `NNNN-YYYY-MM-DD-slug.md` using today's date and the next index.
- Always create/update the transcript as the final step of a change.
- Include an optional "Actions" section listing concrete steps/commits/commands.
 - Export guidance: see [Runbook](process/Runbook.md).
 - Timezone/date: transcript filenames should use the user's local timezone. Configure via [Config](policy/Config.md) or `PROMPTPILOT_TZ`; see tooling notes.
- If `auto_transcript_on_reply` is true in Agent State, the assistant writes a new transcript file at the start of each reply before taking further actions.

## Chat UX
- If `show_turn_status` is true in Agent State, the assistant appends a one-line turn footer to each reply:
  - `Turn Status: complete` when transcript is written and planned actions succeeded
  - `Turn Status: incomplete - reason` when something deferred or blocked

## Changelog
- Every framework change updates [CHANGELOG](../CHANGELOG.md) under Unreleased with a concise bullet.
- On release, move Unreleased items under a version heading with today's date.
- Use conventional commits (e.g., `refactor(fw):`, `docs(fw):`, `feat(fw):`).
- Policy/flow changes also add an entry to [Decision-Log](ai/Decision-Log.md).

## Roadmap Hygiene
- Avoid deleting items from Now/Next/Later unless:
  - Implemented and linked to a release entry in [CHANGELOG](../CHANGELOG.md), or
  - Explicitly removed by the user with a transcript reference, or
- Moved with a note (e.g., reprioritized) and a transcript reference.
- Add a fourth section, Done, for completed items. When work completes, move the item to Done and apply strikethrough formatting (e.g., `~~Item~~`).
- Done entries must include the completion date in parentheses, e.g., `~~Item~~ (2025-10-26)`.
- Every roadmap item (Now/Next/Later/Done) should include a source link to the originating transcript using indexâ€'only labels: `[0001](transcripts/0001-YYYY-MM-DD-*.md)`.

## Link Hygiene
- Any markdown reference to a repository `.md` file must be a clickable link `[text](path)` (not a bare code span).
- README remains curated; add links there only when it improves orientation.
- Use `tools/ref_link_audit.py` to detect bare `.md` references.
 - Normalize weird characters (smart quotes/dashes) via `tools/sanitize_md.py`.

## Roadmap Tooling
- Use `tools/roadmap_done_date.py` to append missing completion dates in Done items.
- Use `tools/roadmap_validate_sources.py` to verify each item includes a transcript source link (indexâ€'only display).
- Use `tools/roadmap_rewrite_links.py` to rewrite roadmap links to indexâ€'only display `[0001]`.

## Git Hooks & Commit Strategy
- Transcript pre-commit hook: enabled. A transcript file for today's date must be staged (one prompt ? one new file); commits without it are blocked.
- Ref-link audit pre-commit hook: enabled; see [Runbook](process/Runbook.md). Hook runs `python tools/ref_link_audit.py`.
- Commit grouping: group related changes into logical commits per prompt; include transcripts and doc updates. Auto-committing at end of prompt is allowed under this policy and must be reflected in transcripts and changelog.

## File Structure Sync
- Keep [File-Structure](../File-Structure.md) in sync with actual repository layout and integration guidance.
- Update it in the same commit as any structural change.

## Integration & Upgrades
- Prefer git subtree for embedding PromptPilot; see [Integration-Guide](../Integration-Guide.md).
- Manage instance upgrades with [Upgrades](process/Upgrades.md); follow gated flow and migration checklist.

## Mini-PAPR Auto-Capture (PromptPilot)
Purpose: PromptPilot is an evolving epistemic system; structural/process changes should be captured as mini-PAPRs automatically to preserve design intent.

Triggers (create a Mini-PAPR in [Architecture](records/Architecture.md))
- Structural change to PromptPilot docs: add/remove/rename/move of files or major sections.
- Policy/process change affecting behavior: updates to [Agent-Contract](policy/Agent-Contract.md), [Playbooks](process/Playbooks.md), [Working-Agreements](policy/Working-Agreements.md), [Integration-Guide](../Integration-Guide.md), [Upgrades](process/Upgrades.md), or [File-Structure](../File-Structure.md).
- New or redefined precedence/routing rules, logging/transcripts rules, or upgrade gates.

Non-triggers (no ADR required)
- Pure copyedits, typo/link fixes, or formatting-only changes not affecting meaning.
- Transcript-only updates.

Checklist (per prompt)
1) Did we change any of the trigger docs or structure? If yes, add a Mini-PAPR entry with Context, Decision, Consequences.
2) Add a brief Decision-Log entry if the change is an AI-process/policy decision tied to a specific prompt/date.
3) Update [CHANGELOG](../CHANGELOG.md) (Unreleased) with a concise bullet.

Decision-Log vs. Mini-PAPR
- Mini-PAPR (Architecture): persistent design choices about structure, rules, or flows that shape future behavior.
- Decision-Log (ai/Decision-Log): dated, prompt-scoped rationale for AI-specific decisions, experiments, or interim policies; may reference the corresponding ADR.





