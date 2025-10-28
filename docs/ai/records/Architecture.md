# Architecture

Keep this high-level. Record major choices as mini-PADRs inline.

## System Sketch
- Product: Sample application (to be selected in Phase 2)
- Framework: PromptPilot docs + tools; stack-agnostic

## Mini-PADRs

### PADR-001: Minimal docs over 25+ artifacts
Status: Accepted
Context: Reduce cognitive load while maintaining traceability.
Decision: Use 6 lifecycle docs + 5 AI docs as the core.
Consequences: Fewer moving parts; rely on playbooks to keep actions predictable.

### PADR-002: Single backlog ([Roadmap](../../Roadmap.md))
Status: Accepted
Context: Avoid duplication between issues/boards and docs.
Decision: Use [Roadmap](../Roadmap.md) for Now/Next/Later.
Consequences: Lightweight planning, easy review.

### PADR-003: Consolidate Instruction Sources
Status: Accepted
Context: Duplicate content existed between the former Sources document and Agent-Contract.
Decision: Canonicalize Instruction Sources & Precedence in Agent-Contract and mirror in README; remove separate Sources doc.
Consequences: Reduced duplication; one source of behavioral truth.

### PADR-004: Policy Consolidation - Option A
Status: Accepted
Context: Policies (transcript, changelog, roadmap, link hygiene, file-structure sync, integration) were spread across multiple docs.
Decision: Adopt a single [Policy Handbook](../policy/Policy-Handbook.md) as the operational policy home. Alternatives considered:
- Option B: Fold all policies into Agent-Contract (single authoritative contract)
- Option C: Split by type (Contract, Working-Agreements, Integration/Upgrades) with cross-links
- Option D: Create a dedicated `docs/policy/` directory with an index and small focused files (Changelog, Transcripts, Roadmap, Link Hygiene, File-Structure sync, Upgrade gating)
Consequences: Clear single place for operating rules; Agent-Contract remains a concise behavioral contract with precedence.

### PADR-005: Automatic Mini-PADR Thresholds (PromptPilot)
Status: Accepted
Context: PromptPilot is an evolving epistemic system; document structure and rules change frequently.
Decision: Establish mini-PAPR auto-capture triggers and checklist (see [Policy-Handbook](../policy/Policy-Handbook.md), Mini-PAPR Auto-Capture section).
Consequences: Reduced cognitive overhead; consistent capture of meaningful changes; improved traceability.

