# Project Overview

## Vision
A compact, practical framework to collaborate with an AI coding agent from inception to release and maintenance, minimizing manual coding while keeping decisions traceable and process light.

## Goals
- Minimize document surface area yet remain complete enough for real delivery
- Make agent actions predictable via clear playbooks and guardrails
- Log prompts/decisions for traceability and learning
- Be stack-agnostic and reusable as a template
- Rigorously define and maintain file system layout for:
  - PromptPilot source (root framework under active development), and
  - The app instance (`app/framework`) that can include user/vendor overrides while tracking PromptPilot updates

## Dual Intent
- PromptPilot: governs, filters, and guides prompting behaviors, enforcing consistent process, policy, and traceability.
- Consumer App(s): any software project created under PromptPilot’s guidance (UI/CLI/services, etc.); PromptPilot aims to keep creation well‑controlled and repeatable regardless of stack.

## Non-Goals
- Heavyweight governance or complex tooling
- Recreating enterprise-scale process artifacts

## Success Metrics (initial)
- Time from prompt → merged change
- Prompt-to-change predictability (agent follows playbooks)
- Decision traceability (prompt → decision → commit → changelog)
- Ease of reuse (turn into template; low edits needed)

## Scope
- Phase 1: finalize docs + process
- Phase 2: build a sample application using this framework
