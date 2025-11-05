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

### PADR-006: Why auto-transcript didn’t show before
Status: Accepted
Context: Users expected a new transcript file to appear automatically for every prompt. Some turns didn’t produce a transcript without an explicit follow-up.
Decision: Record the explanation verbatim for future reference:
“The assistant can only write files during its own turn; there’s no external hook to capture your prompt text pre-send. Pre-commit checks run on commit, not on reply. That’s why I now write the transcript file at the start of my reply (policy toggle) and the hook enforces per-commit presence. If you want a hard guarantee even before my reply, you need a client/editor “pre-send” capture (e.g., a VS Code extension or harness middleware) that writes the prompt to docs/transcripts/ as you hit send.”
Consequences: We add two safeguards the assistant controls (write-on-reply + pre-commit per-prompt enforcement). A hard guarantee requires client-side pre-send capture.

### PADR-007: CHANGELOG enforcement modes (proposal)
Status: Proposed
Context: Auto-append adds concise Unreleased bullets. Sometimes governance changes occur but no bullets are generated (e.g., classification filters or no matching heuristic).
Decision (pending): Consider tightening enforcement to hard-fail when auto-append adds nothing while governance-affecting files are staged.
Options:
- A) Soft warn (current): append if possible; otherwise require manual CHANGELOG edit; enforcer fails only when governance files staged and CHANGELOG not staged.
- B) Hard fail: if governance files are staged and no new bullets were auto-appended, block commit until a bullet is added (either auto or manual).
Consequences: Hard fail increases signal and consistency but may interrupt flow; Soft warn is gentler but risks omissions. Recommendation: pilot A?B once false positives are near-zero.


### PADR-009: Separate Learning Journal from PADRs
Status: Accepted
Context: Some entries recorded as PADRs are not decisions but personal learnings and researchables that inform future architecture/governance.
Decision: Introduce a human-facing `Learning-Journal` (docs/ai/records/Learning-Journal.md) to capture learnings, insights, and references. Reserve PADRs for discrete architectural decisions and their trade-offs.
Consequences: Clearer separation between decisions (PADRs) and learnings; easier review for others while preserving author’s learning path.

### PADR-010: Client pre-send capture (VS Code extension) – proposal
Status: Proposed
Context: To achieve hard guarantees for transcript capture, we need a client-side pre-send hook that writes the user prompt to docs/transcripts/ before assistant reply.
Decision (pending): Explore a VS Code extension that triggers on ‘send’, creating a ‘Pending’ transcript and marking it ‘Final’ upon assistant reply; align with tools/transcript_presend.py.
Consequences: Stronger reliability; introduces client dependency; staged rollout while maintaining current repo-side safeguards.

