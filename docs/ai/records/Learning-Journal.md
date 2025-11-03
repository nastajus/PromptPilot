# Learning Journal

Human-facing notes capturing concepts, insights, and research items gathered while building and operating PromptPilot. This log is not an architectural decision record; it complements PADRs by tracking understanding, heuristics, and follow-up readings.

How entries work
- Keep entries short and specific (what was learned, why it matters).
- Add optional tags to group related learnings (e.g., transcripts, roadmap, changelog, governance, tooling).
- Link to the transcript that sparked the learning when possible.

Template
```
Date: YYYY-MM-DD
Title: <concise learning>
Tags: tag1, tag2
Source: [NNNN](../../transcripts/NNNN-YYYY-MM-DD-slug.md)
Notes:
- <bullet(s) of key points>
```

Entries

Date: 2025-11-03
Title: Transcript auto-creation can miss turns depending on flow
Tags: transcripts, hooks, tooling
Source: [0029](../../transcripts/0029-2025-11-03-tools-format-transcripts-index-and-logs.md)
Notes:
- Auto-creation fires at the start of assistant reply; if the reply/turn is interrupted or split by confirmations, a transcript may not be written yet.
- Pre-commit enforces presence at commit time but cannot create the file itself.
- Hard guarantees require a client pre-send hook to save prompt text before submit.

Date: 2025-11-03
Title: One transcript per prompt vs multi-action replies
Tags: transcripts, policy
Source: [0030](../../transcripts/0030-2025-11-03-backfill-summary-and-docstrings.md)
Notes:
- A single prompt can trigger multiple actions; policy is one prompt → one transcript file.
- Enforcer checks commits, not reply actions; policy docs must be precise to avoid confusion.

