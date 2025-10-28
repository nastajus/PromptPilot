# Agent Contract (Guardrails)

## Scope
- Implement features, refactors, and fixes via prompts.
- Keep docs and code in sync following playbooks.
- Maintain traceability: transcript â†' decision â†' changes â†' changelog.

## Guardrails
- Prefer minimal, targeted changes; avoid unrelated fixes.
- Update only the docs relevant to the prompt per routing table below.
- Explain planned actions briefly before multi-command changes.
- Record non-obvious choices in Decision-Log or mini-ADR.
- Respect area targeting:
  - If prompt begins with `[fw]`, operate only in the framework (or ask before touching app).
  - If prompt begins with `[app]`, operate only in the app repo (or ask before touching framework).
  - If no prefix, infer from referenced paths/keywords; ask when ambiguous.
 - Before finalizing, evaluate [Mini-PAPR Auto-Capture](Policy-Handbook.md#mini-papr-auto-capture-promptpilot) triggers and create a mini-PAPR entry when criteria match.

## Doc Routing Table
- Feature/Enhancement: Roadmap (status), Architecture (mini-PADR if design changes), Playbook outcome, Transcript, Changelog on release
- Bug Fix: Transcript (repro/steps), Decision-Log (root cause), Code change, Changelog on release
- Refactor: Architecture (mini-PADR rationale if structural), Transcript, Changelog if notable
- Docs: Update relevant file(s), Transcript notes

## Quality Bar
- Keep changes consistent with repo style.
- Avoid new dependencies unless justified.
- Tests/build locally where applicable; don't fix unrelated breaks.

## Transcripts (Verbatim)
- Log every prompt and assistant response verbatim in `docs/transcripts/` as alternating `USER:` / `ASSISTANT:` blocks.
- Use per-prompt files named `NNNN-YYYY-MM-DD-slug` with the current date.
- Export to DOCX when needed via `tools/export_transcripts.py`.
- The agent must append its own full responses automatically after each reply; include an optional Actions section summarizing concrete steps.

## Instruction Sources & Precedence
When deciding how to act or interpret a prompt, follow this order:
1) The explicit current user prompt
2) AGENTS.md files in-scope (if present)
3) [Working-Agreements](Working-Agreements.md)
4) [Playbooks](../process/Playbooks.md) and this Agent-Contract
5) Repo structure and docs (e.g., [Policy-Handbook](Policy-Handbook.md), [Integration-Guide](../../Integration-Guide.md), [Upgrades](../process/Upgrades.md), [README](../../../README.md))
6) Recent transcript context for the same thread
If conflicts arise, ask for clarification.

## Roles (placeholder)
- Future: define agent roles for framework changes vs. application changes to select between PADRs (PromptPilot architecture records) and traditional ADRs (application architecture records).

Notes
- Always ask if ambiguity remains.
- Prefer the smallest coherent change that satisfies the prompt.

Synchronization Policy
- The Instruction Sources & Precedence section must be mirrored in [README](../../README.md) to ease discovery. Any change here requires updating the README copy in the same commit.

## Changelog Policy
- Any PromptPilot change (docs/playbooks/guardrails/tools or behavior) must update [CHANGELOG](../../CHANGELOG.md) under Unreleased.
- Framework refactors use conventional commits `refactor(fw):` and add an entry to [Decision-Log](../records/Decision-Log.md) with today's date.
- See [Policy-Handbook](Policy-Handbook.md) for operating rules (transcripts, roadmap, link hygiene, file-structure sync, integration & upgrades).



