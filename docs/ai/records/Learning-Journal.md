# Learning Journal

Human-facing notes capturing concepts, insights, and research items gathered while building and operating PromptPilot. This log complements PADRs by tracking understanding, heuristics, and follow-up readings.

Guidelines
- Keep entries short and specific (what was learned, why it matters).
- Use tags to group related learnings (e.g., transcripts, roadmap, changelog, governance, tooling).
- Include a source transcript link when available.
## 2025-11-03 — Why 0032 was missed
Tags: transcripts, hooks, tooling • [0033](../../transcripts/0033-2025-11-03-why-0032-missed-and-0033.md)
- The “auto-transcript on reply” runs when I explicitly write the file at reply start. That step didn’t fire in that turn (likely due to the sequence of tool/commit operations before writing the transcript). The pre-commit hook only enforces presence at commit time; it doesn’t create the file itself.
- Hard guarantees require a client/editor pre-send hook to save the prompt text before submit. Without that, there can be occasional misses despite strong safeguards.
## 2025-11-03 â€” Transcript auto-creation can miss turns depending on flow
Tags: transcripts, hooks, tooling â€¢ [0029](../../transcripts/0029-2025-11-03-tools-format-transcripts-index-and-logs.md)
- Auto-creation fires at the start of assistant reply; if the reply/turn is interrupted or split by confirmations, a transcript may not be written yet.
- Pre-commit enforces presence at commit time but cannot create the file itself.
- Hard guarantees require a client pre-send hook to save prompt text before submit.

## 2025-11-03 â€” One transcript per prompt vs multi-action replies
Tags: transcripts, policy â€¢ [0030](../../transcripts/0030-2025-11-03-backfill-summary-and-docstrings.md)
- A single prompt can trigger multiple actions; policy is one prompt â†’ one transcript file.
- Enforcer checks commits, not reply actions; policy docs must be precise to avoid confusion.
