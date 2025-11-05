# RFCs (Request for Comments)

A lightweight home for upcoming feature designs that span multiple iterations.

How to use
- Add a section per RFC with: Problem, Goals, Approach (sketch), Risks, Open Questions.
- Link to relevant transcripts, PADRs, and Roadmap items.

## RFC-001: VS Code pre-send transcript capture
- Problem: Occasional missed transcripts without client pre-send capture.
- Goals: Save prompt immediately on send; mark final after reply; align with repo tools.
- Approach: VS Code extension trigger on send; write Pending transcript (same naming rules); listen for assistant reply to finalize; interop with tools/transcript_presend.py.
- Risks: Client dependency; UX integration across editors.
- Open Questions: Multi-editor support; conflict resolution if commit happens mid-reply.
