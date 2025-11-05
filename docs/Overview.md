# Project Overview

## Vision
PromptPilot is a compact, practical framework assisting software development as a wellâ€'behaved companion: collaborate with an AI coding agent from inception to release and maintenance, minimizing manual coding while keeping decisions traceable and process light.

## Goals
- Rigorously define AI behavior so outcomes are reliable and auditable
- Minimize document surface area yet remain complete enough for real delivery
- Compress AI governance into the smallest effective surface that still enables productive software development
- Log prompts/decisions for traceability and learning
- Support learning-by-doing: maintain a human-facing Learning Journal capturing insights and references while evolving PromptPilot
- Be stack-agnostic and reusable as a template
- Rigorously define and maintain file system layout for:
  - PromptPilot source (root framework under active development), and
  - The app instance (`app/framework`) that can include user/vendor overrides while tracking PromptPilot updates

## Dual Intent
- PromptPilot: governs, filters, and guides prompting behaviors, enforcing consistent process, policy, and traceability.
- Consumer App(s): any software project created under PromptPilot's guidance (UI/CLI/services, etc.); PromptPilot aims to keep creation wellâ€'controlled and repeatable regardless of stack.

## Orientation
- What PromptPilot governs: AI behavior, process flow, and decision traceability via a lean set of controls.
- What it does not: prescribe stack or app architecture; those live in the app and use familiar ADRs.
- Records: PromptPilot keeps PAPR (Prompt Architecture Process Records); apps keep ADRs.
- How to change behavior: edit policy docs under `docs/ai` (contract, playbooks, handbook); changes are logged and linked.

## Automation Goals
- Deduce and record Roadmap items from prompts (with confirm step).
- Auto-update CHANGELOG with concise bullets per prompt.
- Always persist transcripts verbatim with correct local date.
- Record decisions in Decision-Log and PAPR entries in Architecture when governance changes occur.
 

## Non-Goals
- Heavyweight governance or complex tooling
- Recreating enterprise-scale process artifacts

## Success Metrics (initial)
- Governance footprint: number of policy docs and average edits per change (lower is better without losing clarity)
- Policy adherence rate: percentage of changes that pass playbook/contract checks without rework
- Traceability completeness: prompt â†' ADR/Decision â†' commit(s) â†' changelog â†' roadmap link
- ADR latency: time from impactful change to miniâ€'ADR capture
- Upgrade lead time: time to propagate a framework change to an app instance
- User effort: average prompts per completed change (optimize for fewer, clearer prompts)

## Scope
- Phase 1: finalize docs + process
- Phase 2: reliable PromptPilot instance update process (subtree flows, gating, migration)
- Phase 3: build a sample application using this framework

Phases 2 and 3 overlap: prioritize establishing a stable upgrade path (Phase 2) while beginning feasibility work on the sample application (Phase 3). Options:
- Sequentialâ€'first: complete upgrade flow endâ€'toâ€'end before broader app work.
- Parallelâ€'light: stabilize core upgrade steps, then proceed with app MVP while refining lessâ€'critical upgrade edges.

## Automation Goals
- Deduce and record Roadmap items from prompts (with confirm step).
- Auto-update CHANGELOG with concise bullets per prompt.
- Always persist transcripts verbatim with correct local date.
- Record decisions in Decision-Log and PAPR entries in Architecture when governance changes occur.

