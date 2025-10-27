# File Structure Guide

This guide shows the current repository structure for PromptPilot (source) and an example consumer app with a PromptPilot instance. Keep this document synchronized with any structural changes.

## PromptPilot (source repo)
```
promptpilot/
  README.md
  VERSION
  .gitignore
  docs/
    Overview.md
    Roadmap.md
    CHANGELOG.md
    Integration-Guide.md
    File-Structure.md
    ai/
      Agent-Contract.md
      Playbooks.md
      Decision-Log.md
      Architecture.md
      Working-Agreements.md
      Runbook.md
      Upgrades.md
      Policy-Handbook.md
      Config.md
    templates/
      Feature.md
      Bug.md
    transcripts/
      README.md
      0001-....md
      ...
  tools/
    export_transcripts.py
    sync_instance.py
    scaffold_app.py
    link_audit.py (optional, see below)
```

## Consumer App (example layout using git subtree)
```
app-repo/
  README.md
  framework/                 # PromptPilot (subtree, tracking main or tag)
    ...                      # same structure as PromptPilot source
  app/
    framework/               # PromptPilot instance (pinned to release tag)
      ...
    src/
      index.html             # hello world
    tests/
    docs/
```

Notes
- `framework/` is the embedded PromptPilot content added via `git subtree`.
- `app/framework/` is the instance for the app; prefer pinning to a release tag for stability.
- Instances can include user/vendor overrides where appropriate; document deviations.

## Sync Policy
- Any structural change to directories or key files in PromptPilot must update this document in the same commit.
- Integration changes (subtree workflows, upgrade steps) must also be reflected here and in [Integration-Guide](Integration-Guide.md).
