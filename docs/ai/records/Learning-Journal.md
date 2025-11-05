# Learning Journal

Human-facing notes capturing concepts, insights, and research items gathered while building and operating PromptPilot. This log complements PADRs by tracking understanding, heuristics, and follow-up readings.

Guidelines
- Keep entries short and specific (what was learned, why it matters).
- Use tags to group related learnings (e.g., transcripts, roadmap, changelog, governance, tooling).
- Include a source transcript link when available.

Entries

## 2025-11-05


### [LJ-005] References for Roadmap vs Changelog heuristics
Tags: heuristics, roadmap, changelog • [0029](transcripts/0029-2025-11-03-learning-format-and-policy-clarification.md)
- - Keep a Changelog (release notes concision and structure)
- - ADR best practices (what merits ADR/PADR vs decision log vs changelog)
- - Product roadmap vs release notes (scope, audience, and criteria differences)

### [LJ-005] Transcript capture explanation (from PADR-006)
Tags: transcripts, hooks, platform • [0023](../../transcripts/0023-2025-11-02-transcript-gaps-and-reliability.md) • [0034](../../transcripts/0034-2025-11-03-learning-format-and-policy-clarification.md)
- ""The assistant can only write files during its own turn; there's no external hook to capture your prompt text pre-send. Pre-commit checks run on commit, not on reply. That's why I now write the transcript file at the start of my reply (policy toggle) and the hook enforces per-commit presence. If you want a hard guarantee even before my reply, you need a client/editor pre-send capture (e.g., a VS Code extension or harness middleware) that writes the prompt to docs/transcripts/ as you hit send.""

### [LJ-001] Transcript auto-creation can miss turns depending on flow
Tags: transcripts, hooks, tooling • [0029](../../transcripts/0029-2025-11-03-tools-format-transcripts-index-and-logs.md)
- Auto-creation fires at the start of assistant reply; if the reply/turn is interrupted or split by confirmations, a transcript may not be written yet.
- Pre-commit enforces presence at commit time but cannot create the file itself.
- Hard guarantees require a client pre-send hook to save prompt text before submit.

### [LJ-002] One transcript per prompt vs multi-action replies
Tags: transcripts, policy • [0030](../../transcripts/0030-2025-11-03-backfill-summary-and-docstrings.md)
- A single prompt can trigger multiple actions; policy is one prompt -> one transcript file.
- Enforcer checks commits, not reply actions; policy docs must be precise to avoid confusion.

### [LJ-003] Why 0032 was missed
Tags: transcripts, hooks, tooling • [0033](../../transcripts/0033-2025-11-03-why-0032-missed-and-0033.md)
- The "auto-transcript on reply" runs when I explicitly write the file at reply start. That step didn't fire in that turn (likely due to the sequence of tool/commit operations before writing the transcript). The pre-commit hook only enforces presence at commit time; it doesn't create the file itself.
- Hard guarantees require a client/editor pre-send hook to save the prompt text before submit. Without that, there can be occasional misses despite strong safeguards.

### [LJ-004] Clarification on "policy" for auto-execution
Tags: transcripts, hooks, platform • [0034](../../transcripts/0034-2025-11-03-learning-format-and-policy-clarification.md)
- It's not a PromptPilot repo policy. It's a platform constraint: I can only run code during my turn via explicit tool calls. There's no guaranteed "pre-send" or "pre-reply-start" hook in the chat client to write a file before I produce content.
- Our mitigation writes the transcript at the start of my reply where possible, but if the turn flow is interrupted (e.g., confirm gates, tool batching), the write can be deferred.
- Pre-commit checks enforce presence at commit time, but they don't create the file. Absolute guarantees require a client/editor pre-send hook.

