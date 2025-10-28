# Playbooks

These flows define how changes proceed and which docs are touched.

## Feature / Enhancement
1) Clarify acceptance and constraints.
2) Update [Roadmap](../../Roadmap.md) (Now/Next/Later/Done).
3) If design changes, add mini-PAPR in [Architecture](../records/Architecture.md).
4) Implement change.
5) Update [CHANGELOG](../../CHANGELOG.md) (Unreleased); move to version on release.
6) Log prompt + response in `docs/transcripts/`.
7) Evaluate [Mini-PAPR Auto-Capture](../policy/Policy-Handbook.md#mini-papr-auto-capture-promptpilot); add mini-PAPR and Decision-Log entry if applicable.

## Bug Fix
1) Capture repro, expected vs actual in transcript.
2) Identify root cause; record in [Decision-Log](../records/Decision-Log.md).
3) Implement fix + minimal tests if applicable.
4) Update [CHANGELOG](../../CHANGELOG.md) (Unreleased); move to version on release.
5) Evaluate [Mini-PAPR Auto-Capture](../policy/Policy-Handbook.md#mini-papr-auto-capture-promptpilot) for framework-impacting flow/rule changes.

## Refactor
1) Define motivation and scope in transcript.
2) Note structural decisions in [Architecture](../records/Architecture.md) if applicable.
3) Implement in small, safe steps.
4) If refactor targets PromptPilot (framework rules/docs/tools), classify as `refactor(fw)` and add an entry in [Decision-Log](../records/Decision-Log.md) with today's date.
5) Update [CHANGELOG](../../CHANGELOG.md) (Unreleased) with a concise bullet.
6) Evaluate [Mini-PAPR Auto-Capture](../policy/Policy-Handbook.md#mini-papr-auto-capture-promptpilot) and add a mini-PAPR when refactor changes rules/structure.

## Docs
1) Update relevant files with concise, actionable content.
2) Reference the change in transcript for traceability.



