# Integration Guide (Subtree preferred)

This repo (PromptPilot) is designed to be embedded into an app repo. Prefer git subtree; submodule is supported as an alternative.

## Structure (recommended)
```
app-repo/
  framework/    # subtree or submodule -> promptpilot
  app/          # your application code
  docs/         # optional app-level docs
```

## Add via Subtree (preferred)
```
git remote add promptpilot <framework-repo-url>
git subtree add --prefix framework promptpilot main --squash
```

Pull updates later:
```
git subtree pull --prefix framework promptpilot main --squash
```

## Making Changes
- Framework changes
  - Edit files under `framework/`
  - Commit changes in the app repo normally (subtree stores content directly)
- App changes
  - Edit under `app/` (or your chosen app structure)
  - Commit/push as usual in the parent repo

## Alternative: Add via Submodule
```
git submodule add <framework-repo-url> framework
git submodule update --init --recursive
```
Update submodule later by checking out a new commit/tag inside `framework/` and committing the pointer in the parent repo.

## Duplication Pattern (Concurrent Dev)
To isolate the app from ongoing framework changes while still consuming PromptPilot:

```
app-repo/
  framework/        # subtree -> PromptPilot (tracking main)
  app/
    framework/      # instance of PromptPilot (subtree pinned to release tag, or vendored copy)
```

Upgrade choices for `app/framework/`:
- Subtree pinned to a tag: `git subtree pull --prefix app/framework promptpilot vX.Y.Z --squash`
- Vendored copy: use `tools/sync_instance.py` to copy changes with a migration checklist

## Prompt Shorthand & Auto-Routing
- Shorthand prefixes:
  - `[fw]` -> target framework (this submodule)
  - `[app]` -> target application repo
- Auto-inference rules (if no prefix):
  - If prompt names any `framework/` path or mentions agent docs/playbooks/contract -> framework
  - If prompt names app files/paths, features, or UI changes -> app
  - If ambiguous -> agent asks to clarify

## Commit Message Conventions
- Use conventional commits plus area tag:
  - `feat(fw): ...`, `fix(app): ...`, `docs(fw): ...`, `refactor(app): ...`
- Cross-cutting work should be split where possible; otherwise reference both areas in the body.

## Releasing
- App repo controls release tags.
- Update `framework/docs/CHANGELOG.md` for framework releases; app repo keeps its own changelog.
