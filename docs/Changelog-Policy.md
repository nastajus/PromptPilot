# Changelog Policy

Scope: PromptPilot framework changes.

Rules
- Every framework change updates [docs/CHANGELOG.md](docs/CHANGELOG.md) under Unreleased with a concise bullet.
- On release, move Unreleased items under a version heading with today’s date.
- Use conventional commits (e.g., `refactor(fw):`, `docs(fw):`, `feat(fw):`).
- Reflect policy or flow changes in [docs/ai/Decision-Log.md](docs/ai/Decision-Log.md) with today’s date.

Template
```
## [Unreleased]
- Short, user-facing bullets of changes

## [X.Y.Z] - YYYY-MM-DD
- Group changes by type if desired
```

