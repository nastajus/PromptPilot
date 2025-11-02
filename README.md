# PromptPilot — Minimal Agentic Project Template

Purpose: a lightweight documentation + process framework to work with an AI coding agent end-to-end (inception → release → maintenance) while keeping cognitive load low.

This repo contains:

- A minimal set of lifecycle docs (vision, roadmap, architecture, ways of working, runbook, changelog)
- AI-specific control docs (agent contract/guardrails, prompting guide, playbooks, decision log)
- Transcript logging with export guidance

Use this as a template for future projects or adapt per stack.

## Quickstart

1) Review docs/Overview.md and edit vision/scope.
2) Skim docs/ai/Agent-Contract.md and docs/ai/Playbooks.md to see how requests are routed and which docs are updated.
3) Log prompts in docs/transcripts/ (this repo already includes the kickoff exchange).
4) Use docs/templates/ when writing new prompts (Feature/Bug).
5) Keep docs/Roadmap.md as the single backlog (Now/Next/Later) and record notable decisions inline as mini-ADRs in docs/Architecture.md or docs/ai/Decision-Log.md if AI-specific.

## Using as a Subtree (recommended)

Recommended structure for an app repo that consumes this framework via git subtree:

`
app-repo/
  framework/           # git subtree add -> this repo (PromptPilot)
  app/                 # your application code
  README.md            # app-level readme
`

Add as subtree (squashed history, tracking main):

`
git remote add promptpilot <this-repo-url>
git subtree add --prefix framework promptpilot main --squash
`

Pull updates later:

`
git subtree pull --prefix framework promptpilot main --squash
`

### Duplication Pattern (optional)
For isolation during concurrent development, mirror the framework into the app too:

`
app-repo/
  framework/        # subtree -> PromptPilot (active development)
  app/
    framework/      # instance of PromptPilot (release snapshot or subtree pinned to a tag)
`

Upgrade options for pp/framework/:
- Subtree pinned to a release tag → git subtree pull --prefix app/framework promptpilot vX.Y.Z --squash
- Vendored copy synced by 	ools/sync_instance.py (in this repo) with a migration checklist

### Alternative: Submodule
If you prefer submodules, see docs/Integration-Guide.md for commands. Subtrees are simpler for consumers and avoid nested submodule gotchas.

## File Map

- [docs/Overview.md](docs/Overview.md) — Vision, goals, non-goals, success metrics
- [docs/Roadmap.md](docs/Roadmap.md) — Single backlog and milestones
- [docs/ai/records/Architecture.md](docs/ai/records/Architecture.md) — High-level design + mini-ADR sections
- [docs/ai/policy/Working-Agreements.md](docs/ai/policy/Working-Agreements.md) — Process, branching, release cadence
- [docs/ai/process/Runbook.md](docs/ai/process/Runbook.md) — How to run, build, test, export transcripts
- [docs/CHANGELOG.md](docs/CHANGELOG.md) — Releases (Keep a Changelog format)
- [docs/ai/policy/Agent-Contract.md](docs/ai/policy/Agent-Contract.md) - Agent scope, guardrails, doc routing table
- [docs/ai/policy/Prompting-Guide.md](docs/ai/policy/Prompting-Guide.md) - Prompt format + tags
- [docs/ai/process/Playbooks.md](docs/ai/process/Playbooks.md) - Feature/refactor/bug/docs workflows
- [docs/ai/records/Decision-Log.md](docs/ai/records/Decision-Log.md) - AI-related decisions not covered by PAPRs
- [docs/Integration-Guide.md](docs/Integration-Guide.md) — Subtree/submodule integration
- [docs/File-Structure.md](docs/File-Structure.md) — Source and instance layouts; sync policy
- [docs/ai/process/Upgrades.md](docs/ai/process/Upgrades.md) — Upgrading PromptPilot instances
- [docs/ai/policy/Policy-Handbook.md](docs/ai/policy/Policy-Handbook.md) — Single home for operating policies
- [docs/transcripts/](docs/transcripts) — Logged exchanges; optional DOCX export
- [docs/templates/](docs/templates) — Prompt templates for Feature/Bug
- [tools/export_transcripts.py](tools/export_transcripts.py) — Optional transcript to DOCX exporter
- [tools/sync_instance.py](tools/sync_instance.py) — Sync vendored instance in app/framework
- [docs/ai/policy/Agent-State.md](docs/ai/policy/Agent-State.md) - Toggleable behaviors (roadmap propose, transcript enforce, etc.)
- [docs/Tools-Guide.md](docs/Tools-Guide.md) - Human-facing guide to tools/
- [tools/scaffold_app.py](tools/scaffold_app.py) - Create minimal app skeleton

## Instruction Sources & Precedence

When deciding how to act or interpret a prompt, PromptPilot follows this order:
1) The explicit current user prompt
2) AGENTS.md files in-scope (if present)
3) [docs/ai/policy/Working-Agreements.md](docs/ai/policy/Working-Agreements.md)
4) [docs/ai/Playbooks.md](docs/ai/Playbooks.md) and [docs/ai/Agent-Contract.md](docs/ai/Agent-Contract.md)
5) Repo structure and docs (e.g., [docs/Integration-Guide.md](docs/Integration-Guide.md), [docs/Upgrades.md](docs/Upgrades.md))
6) Recent transcript context for the same thread

Notes
- Always ask if ambiguity remains.
- Prefer the smallest coherent change that satisfies the prompt.

Synchronization Policy: This section mirrors the canonical section in [docs/ai/Agent-Contract.md](docs/ai/Agent-Contract.md). Any change to one must update the other in the same commit.

## File Structure

See [docs/File-Structure.md](docs/File-Structure.md) for the current repository tree and an example consumer app layout. Keep it updated when structure changes.

## Repos Strategy

- Use two repos:
  - Framework template (this repo: PromptPilot)
  - Product/app repo, with this repo embedded as ramework/ via git subtree
- When ready, turn this repo into a template and create new projects from it.

## Phase Plan

- Phase 1: finalize this minimal doc set and conventions
- Phase 2: apply the framework while building a sample app, iterating both docs and product as we go


