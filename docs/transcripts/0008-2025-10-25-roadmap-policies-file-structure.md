Date: 2025-10-25
Index: 0008

Title: Roadmap policies file structure

USER:
milestone m2 should be updated to reflect the idea that it's placeholder test project to exercise using promptpilot to drive the test pilot's creation. 

in the prior commit, there were some different items in the roadmap bullets that have been deleted. rather than deleting them, i'd like you to retrieve them and restore them to the end of the later section. i'd like some kind of policy written in an appropriate location that will protect additions to the roadmaps now / next / later sections from callous deletion. there should be some criteria that needs to be met before deleting so easily, such as feature is implemented or is explicitly removed by user. 

there remains MD files that aren't linked. sweep for any remaining and update to working links. put a policy somewhere appropriate that ensures all future MDs are automatically linked whenever created or referenced in any other documents.

update overview goal to add the idea that file system structure should be rigorously defined, for both PromptPilot (in the root, which is actively developed source) and it's instanced update-receiving perhaps fully-or-nearly-or-partially duplicate PromptPilot folder structure in the apps path, which can contain user/vendor-specific overrides to the PromptPilot.

generate a filestructure sample of a full hierarchy, of both source and instance versions of PromptPilot, in an easy to understand way, alongside a sample rudimentary "test driver project" such as with /src/ and other standard software development folder structures;  place this file somewhere appropriate, reference it in the root readme, linked, create a policy that ensures it will always be updated to be matching alongside any changes to actual real filesystem layout, and ensure it matches the current layout. 

ASSISTANT:
Updated Roadmap Milestone M2 and restored prior bullets to Later, added Roadmap and Link Hygiene policies in Working-Agreements, enhanced Overview with FS goals, created File-Structure guide with sync policy, added link audit tool and Runbook entry, and updated README links. Logged this exchange.

---
Actions:
- Roadmap: modify M2; append recovered bullets to Later
- Policies: add Roadmap and Link Hygiene policies to Working-Agreements
- Overview: add FS structure goal
- File-Structure: new guide with source/app instance hierarchies; linked from README
- Tooling: add tools/link_audit.py and Runbook instructions
- Changelog: update Unreleased with policy + tooling additions