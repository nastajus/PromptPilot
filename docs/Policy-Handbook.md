# Policy Handbook

Single home for PromptPilot operational policies. Agent-Contract defines scope and precedence; this handbook defines the operating rules.

## Transcripts
- Log every prompt and assistant response verbatim in `docs/transcripts/` as alternating `USER:` / `ASSISTANT:` blocks.
- Per-prompt files: `NNNN-YYYY-MM-DD-slug.md` using today’s date and the next index.
- Always create/update the transcript as the final step of a change.
- Include an optional "Actions" section listing concrete steps/commits/commands.
- Export guidance: see [Runbook](Runbook.md).

## Changelog
- Every framework change updates [CHANGELOG](CHANGELOG.md) under Unreleased with a concise bullet.
- On release, move Unreleased items under a version heading with today’s date.
- Use conventional commits (e.g., `refactor(fw):`, `docs(fw):`, `feat(fw):`).
- Policy/flow changes also add an entry to [Decision-Log](ai/Decision-Log.md).

## Roadmap Hygiene
- Avoid deleting items from Now/Next/Later unless:
  - Implemented and linked to a release entry in [CHANGELOG](CHANGELOG.md), or
  - Explicitly removed by the user with a transcript reference, or
  - Moved with a note (e.g., reprioritized) and a transcript reference.

## Link Hygiene
- Any markdown reference to a repository `.md` file must be a clickable link `[text](path)` (not a bare code span).
- README remains curated; add links there only when it improves orientation.
- Use `tools/ref_link_audit.py` to detect bare `.md` references.

## File Structure Sync
- Keep [File-Structure](File-Structure.md) in sync with actual repository layout and integration guidance.
- Update it in the same commit as any structural change.

## Integration & Upgrades
- Prefer git subtree for embedding PromptPilot; see [Integration-Guide](Integration-Guide.md).
- Manage instance upgrades with [Upgrades](Upgrades.md); follow gated flow and migration checklist.

