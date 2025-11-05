# AI Decision Log

Record AI-specific decisions that don't warrant a mini-ADR in Architecture.

Template
```
Date: YYYY-MM-DD
Prompt Ref: transcripts/<file>
Decision: <what was decided>
Rationale: <why>
Impact: <scope/risk>
Follow-ups: <next steps>
```

Entries
- 2025-10-25 - Kickoff: Adopt minimal doc set (see transcripts/0001-*); impact: improved clarity; follow-up: phase 2 setup
- 2025-10-25 - Rebrand: Framework named PromptPilot; impact: clearer identity; follow-up: update docs and integration guide
- 2025-10-25 - Integration: Prefer git subtree over submodule; impact: simpler consumer flows; follow-up: add Integration-Guide and update README
- 2025-10-25 - Policy: Auto-detect framework changes as refactor(fw) and enforce transcript auto-logging; impact: better traceability; follow-up: update playbooks and agent contract
- 2025-10-25 - Policy: Introduce mini-ADR auto-capture for PromptPilot; impact: consistent architectural history; follow-up: implement rules and checklist per Policy Handbook
- 2025-10-26 - Policy: Enable pre-commit ref-link audit hook; keep transcript hook disabled; encode commit strategy in Policy Handbook; impact: more predictable behavior and reviewability
- 2025-11-02 - Policy: Establish Agent State timezone as source of truth for transcript dates; normalize existing filenames; impact: consistent dating across UTC boundaries; follow-up: add validator
- 2025-11-02 - Policy: Add transcript date validator and require headers (Date/Index); impact: stronger integrity checks; follow-up: backfill headers
- 2025-11-03 - Docs: Reformat Tools-Guide with clickable sections; impact: improved readability; follow-up: maintain via generator in pre-commit
- 2025-11-03 - Docs: Add transcripts index (0000-INDEX.md) grouped by date; impact: faster navigation; follow-up: keep updated automatically

- 2025-11-03 - Proposal: Explore VS Code pre-send extension for hard transcript guarantees; impact: stronger reliability; follow-up: draft RFC-001 and evaluate scope vs multi-editor support
