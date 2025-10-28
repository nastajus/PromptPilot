# Upgrades: Managing Framework Instances

This guide covers upgrading an app's `app/framework/` instance from PromptPilot.

## Options

1) Subtree (recommended)
- Add `promptpilot` remote to the app repo if not present: `git remote add promptpilot <framework-repo-url>`
- Pin `app/framework/` as a subtree to a tagged PromptPilot release.
- To upgrade later: `git subtree pull --prefix app/framework promptpilot vX.Y.Z --squash`, review the changelog, resolve conflicts, test.

2) Vendored Copy (with tooling)
- Copy selected framework files into `app/framework/`.
- Use `tools/sync_instance.py` to create a migration checklist and copy updates safely.

## Gated Upgrade Flow

Trigger: `[app] upgrade: app/framework <- promptpilot@vX.Y.Z`

Steps
1) Dry-run: generate a diff/migration report (no files changed)
2) Review: read [CHANGELOG](../../CHANGELOG.md) for breaking changes; check [Architecture](../records/Architecture.md) mini-PAPRs
3) Apply: perform the sync (or subtree pull to the target tag)
4) Migrate: follow the auto-generated checklist (if any)
5) Test: run build/tests; verify app behavior
6) Commit: conventional commit with area tags, e.g. `chore(app): upgrade framework to vX.Y.Z`

## What's Included/Excluded

Included by default: `docs/ai/`, [Working-Agreements](../policy/Working-Agreements.md), [Runbook](../process/Runbook.md), tooling under `tools/`.

Excluded by default: `docs/transcripts/`, [CHANGELOG](../../CHANGELOG.md) (app has its own), [Roadmap](../../Roadmap.md) (app's roadmap), any app-specific overrides.

## Tooling

`tools/sync_instance.py` supports:
- Source: this repo (PromptPilot)
- Target: `app/framework/` path
- Modes: `--dry-run` (report only) and `--apply`
- Ignore patterns via a built-in list and optional `.promptpilotignore`
