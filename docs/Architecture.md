# Architecture

Keep this high-level. Record major choices as mini-ADRs inline.

## System Sketch
- Product: Sample application (to be selected in Phase 2)
- Framework: PromptPilot docs + tools; stack-agnostic

## Mini-ADRs

### ADR-001: Minimal docs over 25+ artifacts
Status: Accepted
Context: Reduce cognitive load while maintaining traceability.
Decision: Use 6 lifecycle docs + 5 AI docs as the core.
Consequences: Fewer moving parts; rely on playbooks to keep actions predictable.

### ADR-002: Single backlog ([Roadmap](Roadmap.md))
Status: Accepted
Context: Avoid duplication between issues/boards and docs.
Decision: Use [Roadmap](Roadmap.md) for Now/Next/Later.
Consequences: Lightweight planning, easy review.

### ADR-003: Consolidate Instruction Sources
Status: Accepted
Context: Duplicate content existed between the former Sources document and Agent-Contract.
Decision: Canonicalize Instruction Sources & Precedence in Agent-Contract and mirror in README; remove separate Sources doc.
Consequences: Reduced duplication; one source of behavioral truth.
