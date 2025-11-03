Date: 2025-10-27
Index: 0017

Title: Reorg and changelog warning

USER:
Proceed with the docs/ai subfolder reorg now and fix all links (A). 
keep as a warning >160

ASSISTANT:
Reorganized docs/ai into policy/process/records, updated all links and README, adjusted link-audit to accept anchors, and kept CHANGELOG length >160 as a warning (not blocking). Link audits pass.

---
Actions:
- Moved AI docs into docs/ai/{policy,process,records}
- Updated links across the repo and README file map
- Updated tools/ref_link_audit.py to allow anchors
- Ran roadmap tooling and sanitized docs