Date: 2025-10-25
Index: 0010

Title: Policy handbook and transcript fix

USER:
let's go with option A for now. i want you to record this and concisely mention alternatives in a mini ADR.

also this last prompt was not recorded into a transcript file 0009 as expected. please analyze root cause, explain why, propose fix in policy, and if straightforward implement it. i want both the last prompt and full response recorded entirely in that appropriately named file, and i want this prompt recorded as normal in file 0010 as expected.

ASSISTANT:
Adopting Option A with a new Policy Handbook, adding a mini ADR for the choice and alternatives, and fixing transcript omissions with policy + helper tooling. Also backfilled 0009 and logged this exchange as 0010.

Root cause
- No automatic hook exists to persist transcripts; the agent’s "auto-logging" was policy-only and not enforced by a tool or checklist step, so a busy multi-change turn skipped creating the new transcript file.

Fix (policy + helper)
- Policy: The transcript file creation is a mandatory final step for every reply; treats missing transcripts as a policy violation.
- Helper: Added `tools/next_transcript_name.py` to compute the next `NNNN-YYYY-MM-DD-<slug>.md` name using today’s date.
- Handbook: Centralizes transcript rules; Agent-Contract now links to the handbook.

Changes made
- Added `docs/Policy-Handbook.md` consolidating transcript, changelog, roadmap, link hygiene, file-structure sync, and integration/upgrade policies.
- Updated `docs/ai/Agent-Contract.md` to include Policy Handbook in precedence and reference it for operating rules.
- Added ADR-004 in `docs/Architecture.md` documenting Option A and listing Options B/C as alternatives.
- Removed `docs/Changelog-Policy.md` (content folded into the handbook).
- Added `tools/next_transcript_name.py` to standardize transcript filenames.
- Backfilled transcript `0009-2025-10-25-link-policy-and-consolidation-options.md` with your prompt and my full reply; saved this exchange as 0010.

Actions
- Created Policy-Handbook; cross-linked in README and Agent-Contract.
- Deleted Changelog-Policy file; kept policy in the handbook.
- Added helper tool and documented transcript enforcement.