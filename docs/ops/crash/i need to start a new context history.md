
i need to start a new context history. summarize important context for handoff.

Finished working

Here�s a clean handoff so you can start a new context confidently.

Overview

*   PromptPilot drives AI-governed development with minimal, high‑signal docs and strong automation for transcripts, roadmap, changelog, and decisions.
*   Two tracks: PromptPilot (framework rules/docs/tools) and any consumer app (later). Records now clearly separate Decisions (PADRs) vs Learnings.

Key Docs

*   Architecture (PADRs): docs/ai/records/Architecture.md

*   PADR‑001�009; notable:

*   PADR‑006: Transcript capture reliability (concise decision; explanation moved to Learning-Journal)
*   PADR‑008: Separate Learning Journal from PADRs
*   PADR‑009: VS Code pre‑send capture proposal

*   Learning Journal (LJ): docs/ai/records/Learning-Journal.md

*   Date‑grouped, indexed LJ‑001�LJ‑005; entries include original and latest transcript links as applicable.

*   Roadmap: docs/Roadmap.md

*   Single backlog: Now / Next / Later / Done / Defer. Index‑only transcript links required. Later includes �VS Code extension for pre‑send transcript capture�.

*   RFCs: docs/ai/records/RFCs.md

*   RFC‑001: VS Code pre‑send transcript capture.

*   Policy Handbook: docs/ai/policy/Policy-Handbook.md

*   ADR transition best practice (update vs new, with cross‑links); RFC guidance for multi‑iteration features.

*   Decision Log: docs/ai/records/Decision-Log.md

*   AI‑specific decisions not warranting PADR; includes VS Code pre‑send exploration entry.

*   Changelog: docs/CHANGELOG.md

*   Unreleased (auto‑appended bullets per turn) + last tagged release.

Transcripts

*   Format (required sections, H3):

*   �### Prompt Summary�, �### Actions Summary�, �### User Prompt (verbatim)�

*   Enforced by: tools/ensure\_transcript\_sections.py (pre‑commit). Missing sections get placeholders.
*   Index: docs/transcripts/0000-INDEX.md (grouped by date; shows Summary/Title).
*   Date/timezone: America/Toronto from agent state; normalizer tool fixes mismatches.

Automation & Hooks (pre‑commit)

*   Sanitize Markdown punctuation: tools/sanitize\_md.py
*   Roadmap link validator: tools/roadmap\_validate\_sources.py (index‑only links)
*   Ref link audit: tools/ref\_link\_audit.py
*   Changelog auto‑append + enforce: tools/changelog\_auto\_append.py, tools/ensure\_changelog\_updated.py
*   Transcript per‑prompt check: tools/ensure\_transcript\_per\_prompt.py
*   Transcript date validator: tools/validate\_transcript\_dates.py
*   Transcript header/backfill + index: tools/transcripts\_add\_headers.py, tools/gen\_transcripts\_index.py
*   Transcript sections enforcement: tools/ensure\_transcript\_sections.py
*   Tools Guide regen: tools/gen\_tools\_doc.py

Agent State (toggles): docs/ai/policy/agent\_state.json

*   timezone, auto\_propose\_roadmap, status\_with\_every\_reply, auto\_transcript\_on\_reply, transcript\_enforce, show\_turn\_status, mentions\_policy\=keep\_first\_and\_last\_3

Tools you�ll use most

*   add\_learning.py � append LJ entries (multi‑source; applies mentions policy)
*   transcript\_presend.py � optional local �pending/finalize� helper before VS Code extension
*   gen\_tools\_doc.py � regenerates Tools Guide (auto in pre‑commit)
*   normalize\_transcript\_dates.py, fix\_transcript\_double\_date.py � transcript date/slug hygiene

Recent decisions/changes

*   Moved PADR‑006 explanation to Learning‑Journal; left PADR‑006 as a concise decision.
*   Renumbered PADRs (closed gaps) and cleaned artifacts.
*   Added RFC‑001 and Roadmap Later item for VS Code pre‑send capture.
*   Shared mentions policy helper added (tools/mentions\_util.py) and applied in add\_learning.
*   Transcript sections standardized to H3 and enforced.

Open items / next steps

*   Decision‑Log reformat (group by date with H3) + small formatter tool and policy entry.
*   RFC‑002: Transcript navigation alternatives (anchors/TOCs, richer index pages, lightweight viewer, or minimal MD + companion tech plan doc).
*   Option: extend shared �mentions� policy to Roadmap references automatically.
*   Optional stronger Tools‑Guide enforcement (fail if tools change but guide not staged).

Practical prompts and shortcuts

*   To ensure a transcript with summaries + verbatim in the same turn, append:

*   �tx:full� (short) or �Transcribe with summary+actions+verbatim�

*   To add a learning with multiple sources:

*   �Add LJ:  notes: �; sources: \[000x\], \[00yy\]�

*   To propose a design: �Start RFC: problem/goals/approach/risks/open‑questions: ��
*   To toggle status footer: set show\_turn\_status in docs/ai/policy/agent\_state.json

Where to record what

*   Big plan/sequencing → Roadmap (Now/Next/Later/Done/Defer) with index‑only links.
*   Concrete decisions/trade‑offs → PADRs in Architecture.
*   AI‑specific but smaller calls → Decision‑Log.
*   Learnings/references → Learning‑Journal (date‑grouped, LJ indices).
*   Multi‑iteration technical designs → RFCs (high‑level) + (if needed) a companion �Tech Plan� doc per RFC (proposal for RFC‑002).

Failure root cause (recent)

*   Missed transcripts can occur when �write‑on‑reply� doesn�t run in an interrupted turn; pre‑commit enforces presence at commit time but doesn�t create on reply automatically. Hard guarantees require client pre‑send (future VS Code extension). Documented in Learning‑Journal.

If you want, I can immediately:

*   Reformat Decision‑Log and add its formatter + policy entry.
*   Create RFC‑002 (Transcript Navigation) with alternatives and link to a proposed �Tech Plan� companion template.
*   Extend mentions policy to Roadmap items.

Reformat Decision‑Log and add its formatter + policy entry.