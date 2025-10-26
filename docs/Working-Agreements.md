# Working Agreements

## Process
- Prompts are primary input. Agent follows playbooks and updates docs accordingly.
- For multi-step work, agent posts a short plan and updates it as steps complete.
- Decisions go into `docs/Architecture.md` (mini-ADRs) or `docs/ai/Decision-Log.md` if AI-specific.
- All major changes get a `docs/CHANGELOG.md` entry when released.

## Areas & Shorthand
- Two areas when embedded in an app (via subtree or submodule): `framework/` (this repo) and the application repo.
- Prompt prefixes:
  - `[fw]` → framework changes
  - `[app]` → application changes
- Auto-inference: If the prompt references `framework/` paths, guardrails, playbooks, or agent docs, assume framework. If it references app files/features, assume app. If ambiguous, ask.

## Change Classification
- Any prompt that alters PromptPilot’s structure, docs, playbooks, guardrails, or tools is a refactor of the framework.
- Record as `refactor(fw): ...` and add a Decision-Log entry when a notable policy/flow changes.

## Branching & PRs (suggested)
- Main is always releasable. Use feature branches for work.
- Small, frequent PRs mapped to a single prompt when possible.

## Releases
- Tag releases and update `docs/CHANGELOG.md` under a version heading.

## Commits
- Conventional commits with area tags, e.g. `feat(fw):`, `fix(app):`, `docs(fw):`.

## Document Routing (summary)
- Feature/refactor: Playbook → Roadmap tick, Architecture if design changed, Changelog on release
- Bug: Playbook → Transcript + Decision-Log (root cause), Changelog on fix
- Docs-only: Update relevant file(s); note in transcript
