Date: 2025-11-05
Index: 0036
Title: VS Code pre-send RFC, ADR migration, and sanitization
Summary: Add RFC-001 and PADR-010 proposal; migrate references to Learning-Journal; sanitize docs; update roadmap intro

USER:
update roadmap intro to include defer; analyze ADRs for learnables; sanitize weird chars; add roadmap later item for VS Code extension and justify in ADR; explain distinctions across Changelog/Decision-Log/Roadmap; propose a home for future designs; transcribe this.

ASSISTANT:
Updated Roadmap intro; migrated PADR-008 to Learning-Journal; sanitized docs; added Later item and PADR-010; added RFCs.md with RFC-001; captured Decision-Log and CHANGELOG; added LJ entry about RFCs; this transcript records changes.

---
### Prompt Summary
- Update Roadmap intro, migrate an ADR to Learning Journal, sanitize docs, and plan VS Code pre-send extension with PADR and RFC.

### Actions Summary
- Updated Roadmap intro; migrated PADR-008 to Learning Journal; sanitized docs; added Later item and PADR-010 (now PADR-009); added RFCs.md with RFC-001; Decision-Log and Changelog updated.

### User Prompt (verbatim)
update roadmap intro to include the word defer
analyze the existing ADR records for any items that would be more appropriately recording into the learning journal, refactor any clearly obvious ones by removing and adding with correct ordered indexes. i'm considering the last few ADR entries but i want to see if you agree. 

i don't really understand 
examine for weird characters, i see more coming up. try to remove and try to report why keeps happening, it's like a repeated lapse over time.

add a roadmap item to later for VSCode extension, and justify it in a new ADR. if it's already mentioned in an existing ADR, update it appropriately. i don't want duplication, however, i'm unsure of a best practice regarding this situation. when a stored idea transitions to an implementation intention, should the original ADR be updated or a new one created? idk, i look to you for best practice. try to encode such best practices into policies and tools where possible.  

regarding the vscode upcoming extension, look for any appropriate changelog entries, any appropriate decsion log entries, roadmap entries, and tell me how you distinguish appropriately in each level/abstraction for those areas new updates for what's to come for vscode extension

I don't want to build the vscode extension yet, but i want some way to see what you intend to do, via the network of markdown files. if none are suitable to present this within, please advise me of proposed changes in this file structure that can best contain such an upcoming feature/function/ i don't know what to call it, but i know it's big and will take at least a few iterations to execute.  i'd prefer to minimize adding new files, but if my current format is bad for that, i can accept a change that's appropriate, a "home" for such future plans/designs. i guess i'm looking for a way to encapsulate what you'd technically do, and i'm struggling to recall the ideal language for this, so please also tell me what the ideal language for this is, and put into a learnable also.

transcribe this.

