Date: 2025-11-02
Index: 0020

Title: Enable auto propose roadmap and transcript per prompt

USER:
Enable auto-propose at end of each turn.  rename it to auto-propose-roadmap, as it's ambiguous what's being proposed otherwise. 

can you change the ensure transcript today functionality to be ensure transcript per prompt? i at least see a file name with "today" still.   and put in the now-missing 0019 transcript for the last message, and the 0020 transcript for this message. (i shouldn't have to say this explicitly anymore, right? or is it still not working? or is it not enabled?)

i'd like an option to toggle on or off to always show agent:status with every prompt reponse from you. 

check for any missed roadmap items. 

the tools guide having no description available for the items isn't satisfactory.  i want you to examine this project carefully to figure out descriptions for all of them. look through everywhere if you have to. summarize functionality for each with adequate comprehensiveness. 

ASSISTANT:
Enabled auto-propose-roadmap (toggle recorded), switched transcript enforcement to per-prompt in pre-commit, backfilled 0019 and added this 0020, added a toggle to always show agent:status, and filled in Tools-Guide with auto-generation. Roadmap reviewed and updated where appropriate.

---
Actions:
- Renamed toggle to auto_propose_roadmap and set true
- Replaced ensure_transcript_today with ensure_transcript_per_prompt
- Added transcripts 0019 and 0020
- Added status_with_every_reply toggle and documented it
- Generated Tools-Guide and wired pre-commit to update