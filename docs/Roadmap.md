# Roadmap

Single backlog: Now / Next / Later / Done.

## Now
- Decide final layout for `framework/` (PromptPilot), `app/`, and `app/framework` instance [0003](transcripts/0003-2025-10-24-duplication-upgrades.md)
- Confirm git strategy: subtree for `framework/` and instance; define reference/tag policy [0004](transcripts/0004-2025-10-24-subtree-refactor-policy.md)
- Define and document upgrade path from root framework -> app instance [0003](transcripts/0003-2025-10-24-duplication-upgrades.md)

## Next
- Design and implement automatic mini-ADR rules for PromptPilot changes [0011](transcripts/0011-2025-10-26-mini-adr-rules-and-updates.md)
- Bootstrap sample app scaffold (hello world) and add PromptPilot via subtree [0005](transcripts/0005-2025-10-24-subtree-commits.md)
- Draft migration checklist templates for upgrades [0003](transcripts/0003-2025-10-24-duplication-upgrades.md)
- Auto-generate concise CHANGELOG bullets per prompt [0015](transcripts/0015-2025-10-27-three-transcripts-and-abcde.md)
- Wire roadmap_ingest to auto-propose items with confirm step [0015](transcripts/0015-2025-10-27-three-transcripts-and-abcde.md)
- Formalize roles routing (framework/app) to choose PAPR vs ADR [0014](transcripts/0014-2025-10-27-gaps-and-plan.md)

## Later
- Promote PromptPilot to a reusable template [0005](transcripts/0005-2025-10-24-subtree-commits.md)
- Add optional automation (pre-commit hooks, transcript indexer) [0008](transcripts/0008-2025-10-25-roadmap-policies-file-structure.md)
- Finalize minimal docs and playbooks [0001](transcripts/0001-2025-10-24-kickoff.md)
- Choose stack and scope for the sample app [0001](transcripts/0001-2025-10-24-kickoff.md)
- Bootstrap app and wire CI basics [0005](transcripts/0005-2025-10-24-subtree-commits.md)
- Extract docs into a reusable template repo [0005](transcripts/0005-2025-10-24-subtree-commits.md)


## Done
- ~~Stand up transcript logging and export path~~ (2025-10-26) [0001](transcripts/0001-2025-10-24-kickoff.md)
- ~~Add Integration-Guide and subtree guidance~~ (2025-10-26) [0004](transcripts/0004-2025-10-24-subtree-refactor-policy.md)
- ~~Add Policy Handbook consolidating operating policies~~ (2025-10-26) [0010](transcripts/0010-2025-10-25-policy-handbook-and-transcript-fix.md)
- ~~Add link audit tools and policies~~ (2025-10-26) [0008](transcripts/0008-2025-10-25-roadmap-policies-file-structure.md)
- ~~Reorganize docs/ai into policy/process/records~~ (2025-10-27) [0015](transcripts/0015-2025-10-27-three-transcripts-and-abcde.md)
- ~~Add roadmap ingest and changelog suggester helpers~~ (2025-10-27) [0015](transcripts/0015-2025-10-27-three-transcripts-and-abcde.md)
- ~~Add Overview Orientation section~~ (2025-10-27) [0015](transcripts/0015-2025-10-27-three-transcripts-and-abcde.md)
 - ~~Enable transcript per-prompt enforcement~~ (2025-10-27) [0020](transcripts/0020-2025-11-02-enable-auto-propose-roadmap-and-transcript-per-prompt.md)
 - ~~Add Agent State toggles and status printer~~ (2025-10-27) [0019](transcripts/0019-2025-11-02-auto-propose-and-state-system.md)
- ~~Auto-generate Tools-Guide from tool docstrings~~ (2025-10-27) [0021](transcripts/0021-2025-11-02-add-tool-docstrings.md)
- ~~Normalize transcript dates to Agent State timezone~~ (2025-11-02) [0024](transcripts/0024-2025-11-02-papr6-and-date-fix.md) [0025](transcripts/0025-2025-11-02-defer-hard-capture.md) [0026](transcripts/0026-2025-11-02-turn-status-and-transcripts.md)
- ~~Remove stray "-10-27-" from transcript slugs 0019–0023~~ (2025-11-02) [0028](transcripts/0028-2025-11-02-clean-double-date-and-validate.md)
- ~~Add transcript headers (Date/Index) and validator (header vs filename)~~ (2025-11-03) [0029](transcripts/0029-2025-11-03-tools-format-transcripts-index-and-logs.md)
- ~~Add transcripts index (0000-INDEX.md) grouped by date~~ (2025-11-03) [0029](transcripts/0029-2025-11-03-tools-format-transcripts-index-and-logs.md)
- ~~Reformat Tools-Guide with clickable links and section layout~~ (2025-11-03) [0029](transcripts/0029-2025-11-03-tools-format-transcripts-index-and-logs.md)

## Defer
- Bulletproof pre-send capture (client/editor hook) — reason: out-of-scope at present [0025](transcripts/0025-2025-11-02-defer-hard-capture.md)
## Milestones (draft)
- M1: Framework ready (Phase 1 complete)
- M2: Placeholder Test Driver app created and driven end-to-end by PromptPilot (Phase 2 base)
- M3: Template repo published and reused







