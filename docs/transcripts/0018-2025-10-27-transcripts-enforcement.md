Date: 2025-10-27
Index: 0018

Title: Transcripts enforcement

USER:
you mentioned the following: a turn is skipped again, we can add an optional pre-commit check for “a transcript with today’s date exists” (you previously asked to keep it off, which I’m honoring)., which a appreciate. however i've decided that keeping a record of every prompt in a transcript file is a top priority for me. it's basically infuriating that i can lose this prompt history and cannot access it.  we now have two prior prompts unwritten, and you said what seemed to me like you'd basically merge several prompts into one file, which i do not want to ever happen for the the transcripts. please make whatever changes are necessary that all prompts are always persisted. and please write files 0016 0017 to capture the last two unwritten prompts, and 0018 for this message itself. i'm tired of repeating to manually capture. do whatever changes it takes to ensure the highest reliability of persisting all prompts into transcripts.

ASSISTANT:
Enabled transcript pre-commit enforcement (one prompt → one new file with today’s date), added ensure_transcript_today.py to the hook, and created 0016, 0017, and this 0018 with full content. Also clarified “one prompt, one file” in policy and kept Roadmap formatting clean.

---
Actions:
- Added tools/ensure_transcript_today.py and wired it in .githooks/pre-commit
- Updated Policy-Handbook Git Hooks section (transcript hook enabled)
- Backfilled transcripts 0016 and 0017 and added 0018
- Verified link audits; Roadmap formatting fixed