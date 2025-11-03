USER:
Clean double-date slugs in 0019–0023 by removing the stray “10-27”.
Add a small validator that flags any transcript whose filename date disagrees with a header timestamp  before commits.
transcribe this and prior missed recent prompts 

ASSISTANT:
Implemented slug cleanup for 0019–0023 (removed “-10-27-”), added tools/validate_transcript_dates.py and wired it into .githooks/pre-commit. This file records the request; subsequent replies will append details per policy.
