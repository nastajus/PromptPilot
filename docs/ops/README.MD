# PromptPilot Operational Knowledge Structure

This document describes how to organize and track operational knowledge in PromptPilot — including context collapse events, handoffs, incident reports, and lessons learned. It integrates with existing docs, tools, and transcripts for both developer collaboration and personal learning continuity.

---

## 📁 Recommended Folder Structure

```
promptpilot/
  docs/
    ops/                      # operational knowledge & history
      README.md               # what lives here and how to use it
      incidents/              # “what went wrong, when, and how we fixed it”
        INC-20251108-context-collapse-codex.md
        INC-20251024-tokens-exceeded-run.md
      handoffs/               # human ↔ agent ↔ tool handoff guides & checklists
        HND-0001-codex-to-local-edit.md
      snapshots/              # raw captures (zips/json) referenced by incidents
        SNP-20251108T1832Z-codex-context.json
      heuristics/             # short, reusable rules to prevent repeats
        HEU-context-budgeting.md
      templates/
        Incident.md
        Handoff.md
        Heuristic.md
```

### Why under `docs/ops/`?

* Keeps it **documentation-first**, easily viewable on GitHub.
* Separates **policies** (`docs/ai/`) from **history** (`docs/transcripts/`).
* Makes PromptPilot self-contained and reusable for:

  * **(A)** Other developers (policy/tool driver).
  * **(B)** Your personal knowledge tracking and learnables.

---

## 🧭 Naming & ID Conventions

| Type           | Format                            | Example                                  |
| -------------- | --------------------------------- | ---------------------------------------- |
| **Incidents**  | `INC-YYYYMMDD-<slug>.md`          | `INC-20251108-context-collapse-codex.md` |
| **Handoffs**   | `HND-####-<slug>.md`              | `HND-0001-codex-to-local-edit.md`        |
| **Snapshots**  | `SNP-YYYYMMDDThhmmZ-<slug>.<ext>` | `SNP-20251108T1832Z-codex-context.json`  |
| **Heuristics** | `HEU-<topic>.md`                  | `HEU-context-budgeting.md`               |

---

## 🔗 Linkage Across Documents

Each **Incident** should reference related materials:

* `docs/transcripts/` — Verbatim logs or AI dialogues.
* `docs/ai/Decision-Log.md` — Add an “Incident(s)” column for cross-references.
* `snapshots/` — Context exports, dumps, JSON captures.
* `handoffs/` — Recovery or transition procedures.
* `heuristics/` — Lessons turned into rules.

---

## 🧩 Templates

### 🧱 Incident Template (`docs/ops/templates/Incident.md`)

```md
# Incident: <short title>
ID: INC-YYYYMMDD-<slug>
Date: YYYY-MM-DD
Severity: S0|S1|S2|S3
Status: open|mitigated|closed
Owner: <name/role>

## Summary
Brief operator-friendly description.

## Symptoms
- What was observed (UI, logs, behavior)

## Impact
- Who/what was affected

## Timeline
- 13:42Z Trigger observed
- 13:45Z Snapshot captured: SNP-20251108T1345Z-...
- 14:02Z Mitigation applied: link to HND-0001...

## Root Cause
Hypotheses → confirmed cause.

## Mitigation
Steps taken (link to handoff if applicable)

## Artifacts
- Snapshots: `../snapshots/SNP-...json`
- Transcripts: `../../transcripts/0007-...md`
- Commits/PRs: <sha links>

## Follow-ups
- [ ] Add heuristic HEU-...
- [ ] Update Decision-Log

## Lessons / Heuristics
Link or summarize insights here.
```

### 🔁 Handoff Template (`docs/ops/templates/Handoff.md`)

```md
# Handoff: <name>
ID: HND-####-<slug>
Intent: e.g., “When Codex plan stalls, move to local edit safely”
Preconditions: tools, permissions, context size, etc.

## Steps (Checklist)
1. Capture snapshot → `tools/capture_context.py` → SNP-...
2. Export active transcript ID …
3. Apply safe-mode edits …
4. Verify …

## Failure Modes & Recovery
- If X → do Y (link to incident examples)

## Inputs/Outputs
- Inputs: paths, env vars
- Outputs: files, status signals
```

### 💡 Heuristic Template (`docs/ops/templates/Heuristic.md`)

```md
# Heuristic: <short name>
ID: HEU-<topic>
Problem: (one sentence)
Rule: (actionable, testable wording)
Examples: (2–3 concrete cases)
Related Incidents: INC-..., INC-...
```

---

## 🔧 Tooling (Optional but Useful)

```
tools/
  ops/
    capture_context.py     # dumps Codex context → SNP-*.json
    new_incident.py        # scaffolds from template with IDs/dates
    link_incident.py       # appends crossrefs into Decision-Log.md
```

---

## 🚀 Minimal Setup to Start

You can begin lean:

```
docs/ops/
  incidents/
  templates/
```

Add `handoffs/`, `snapshots/`, and `heuristics/` as your first real examples emerge.

---

### Outcome

This structure gives you:

* A clean separation between **incident learning** and **daily logs**.
* A searchable, linkable record of what failed, how you recovered, and what rules emerged.
* A foundation that’s equally useful for **collaborators** and **your own reflective learning**.
