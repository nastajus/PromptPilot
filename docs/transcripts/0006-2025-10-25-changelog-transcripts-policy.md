Date: 2025-10-25
Index: 0006

Title: Changelog transcripts policy

USER:
so far 3 different prompts have resulted in 3 different major changes to the structure of this pp system, but nothing is marked in the docs/CHANGELOG.md file. let's consider it as a promptpilot change log. do your best to try to determine and summarize all the changes so far since this project's inception into that file. please update so that this happens automatically.


transcripts are still not working as requested verbatim. they are recording my input prompts, and they do have a concise summary of your results, but are missing your longform detailed reponses i see in codex chat replies. i want it all there. nothing is there indicating your low level actions/results after i submit my prompt. change whichever files would best govern this behavior, and make it happen automatically moving foward for all prompts, without my needing to request it. it should always be your final action, before/during/after you report back to me in codex all your acts.

also, i need clearer formatting in the transcripts to distinguish between user and assistant. add emphasis somehow, make it capitalized, make it a newline, something . and persist these instructions into the system in an appropriate location.

also it seems you're not dating the transcript files correctly, 0002, 0003, 0004, 0005 were all today. please udpate the instructed behavior stored within pp system to make this format be dynamically updating the file names used to create transcript files to use the correct current date, and not just the initial date that started this. similarly, the Decision-Log is also containing the same wrong dates. please update the appropriate files to ensure this doesn't happen again. i want as much automatic well-behaved predictable behavior as possible. 
there are various markdown files that aren't linked. please update all of them. 
put all these into an appropriate policy location

ASSISTANT:
Implemented automatic transcript policy (uppercase roles, per-prompt files with current date, verbatim replies), strengthened changelog policy and updated the changelog with a 0.1.0 release, added clickable links across docs, corrected Decision-Log dates, and documented policies.

---
Actions:
- Updated transcript format rules and exporter to accept uppercase roles
- Revised Agent-Contract, Playbooks, Working-Agreements with auto-logging and changelog requirements
- Added Changelog-Policy; reorganized CHANGELOG with [0.1.0]
- Corrected dates in Decision-Log; added transcript file for this prompt with today’s date
- Added links in README file map and sources