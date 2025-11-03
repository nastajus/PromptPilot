# Agent State (Toggles)

This file lists toggleable agent behaviors. Source of truth: `docs/ai/policy/agent_state.json`. Use `tools/agent_state.py` to print or change values.

Current toggles
- auto_propose_roadmap: when true, propose Roadmap entries at end of turn and ask to apply
- transcript_enforce: when true, pre-commit blocks without a transcript for today
- changelog_warn_len: max recommended Unreleased bullet length (warning only)
- mentions_policy: keep_first_and_last_3 for roadmap item transcript mentions
- records_mode: papr_for_promptpilot_and_adr_for_app (routing planned via roles)
- integration_strategy: subtree (preferred)
- status_with_every_reply: when true, assistant prints agent:status after each reply
 - auto_transcript_on_reply: when true, assistant writes a transcript file at the start of each reply

Invocation in chat
- Type "agent:status" to have the assistant print a summary of current toggles (it reads agent_state.json).

Notes
- Changes to `agent_state.json` should be committed with a brief rationale in the transcript and, if policy-affecting, a Decision-Log entry.
