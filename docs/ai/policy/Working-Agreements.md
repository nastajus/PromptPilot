# Working Agreements

## Process
- Prompts are primary input. Agent follows playbooks and updates docs accordingly.
- For multi-step work, agent posts a short plan and updates it as steps complete.
- Decisions go into [Architecture](../records/Architecture.md) (mini-PAPRs) or [Decision-Log](../records/Decision-Log.md) if AI-specific.
- All major changes get a [CHANGELOG](../../CHANGELOG.md) entry when released.

## Areas & Shorthand
- Two areas when embedded in an app (via subtree or submodule): `framework/` (this repo) and the application repo.
- Prompt prefixes:
  - `[fw]` -> framework changes
  - `[app]` -> application changes
- Auto-inference: If the prompt references `framework/` paths, guardrails, playbooks, or agent docs, assume framework. If it references app files/features, assume app. If ambiguous, ask.

## Change Classification
- Any prompt that alters PromptPilot's structure, docs, playbooks, guardrails, or tools is a refactor of the framework.
- Record as `refactor(fw): ...` and add a Decision-Log entry when a notable policy/flow changes.

## Branching & PRs (suggested)
- Main is always releasable. Use feature branches for work.
- Small, frequent PRs mapped to a single prompt when possible.

## Releases
- Tag releases and update [CHANGELOG](../../CHANGELOG.md) under a version heading.

## Commits
- Conventional commits with area tags, e.g. `feat(fw):`, `fix(app):`, `docs(fw):`.

## Roadmap Policy
- Do not delete items from Now/Next/Later without one of:
  - Implemented and linked to a release entry in [CHANGELOG](../../CHANGELOG.md), or
  - Explicitly removed by the user with a transcript reference, or
  - Moved between sections with a note stating the reason (e.g., reprioritized) and a transcript reference.
- When unsure, move to Later with a short note instead of deleting.
 - Completed items should be moved to the Done section and rendered with strikethrough formatting (e.g., `~~Item~~`).

## Link Hygiene Policy
- Any markdown reference to another `.md` file inside repository docs must be a clickable link (use `[text](path)`), not a bare code span.
- README is curated (not exhaustive); add links there only when it improves orientation.
- Maintain cross-links between policy sections (e.g., Instruction Sources mirrored in README and Agent-Contract).
- Use `tools/ref_link_audit.py` to report bare `.md` references inside docs, and `tools/link_audit.py` to ensure curated files are linked where intended.

## File Structure Sync
- Keep [File-Structure](../../File-Structure.md) in sync with the actual repository layout and integration guidance.
- Any structural change to directories or key files must update that document in the same commit.

## Document Routing (summary)
- Feature/refactor: Playbook -> Roadmap tick, Architecture if design changed, Changelog on release
- Bug: Playbook -> Transcript + Decision-Log (root cause), Changelog on fix
- Docs-only: Update relevant file(s); note in transcript
