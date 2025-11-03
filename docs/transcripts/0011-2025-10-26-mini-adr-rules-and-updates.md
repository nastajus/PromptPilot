Date: 2025-10-26
Index: 0011

Title: Mini adr rules and updates

USER:
i am unsatisfied with the current architecture update history. it's rarely updating the way i expected it to.  i realize part of this is due to the nature of promptpilot, it's a primarily AI-driven web of markdown documents, and not a traditional software layout/structure.  hence i'd like us to design a distinct type of an automatic ruleset for you to check for every prompt, to better decide what to include.

i'm constantly changing the layout and the relationship ordering and the content of these documents in the promptpilot portion of this project, so every change feels significant and worthy of inclusion as a mini adr to me as the user. i'm trying to craft a rule to allow for you, the ai, to decide a threshold for inclusivity to include noteworthy so-called mini ADR changes automatically. i'm trying to delegate away this responsibility to you, so that i can free up myself from this cognitive overhead burden.  PromptPilot is more of an evolving epistemic system — where documents represent thinking modules, not static components. so the promptpilot itself needs a custom rule.

help me design a way for you to handle this need, and to store it appropriately within the current set of documents that this project references. i assume some section or document referenced from agent-contract is the appropriate area, perhaps playbook? i'm uncertain at this stage, and look to you for a best practice guidance/recommendation to choose from. if the current document set doesn't suitably encapsulate this need, propose to me a new file structure that better captures it. give me choice layouts to select from. however i feel like the existing files should probably handle this need well enough. 

update the roadmap to include the very first item in next as a concise summary of this need, as we're actively working on this now. 
update the overview to somehow better explain the at least bifurcated intention of this overall superset project, which is to have promptpilot control and filter and reign and guide the prompting behaviors, to have a well-controlled app-creation process, (such as an emotion wheel as an example -- i don't exactly want you to say emotion wheel here, but more want you to find a generic way to describe any potential software project here). 
i'm explicitly saying to udpate the architecture with a mini adr for this in some meaningful way. subsequent  prompts ideally handle this automatically without my saying this. 
update decision-log appropriately. i am as yet unsure what level of detail distinguishes between decision-log entries and the newly evolving mini adr entries, but for this moment i just want something updated there. you can also make suggestions for me a best practice how i can avoid mixing up the two, as right now the decision-log and the architecture updates seem quite similar to me. 

ASSISTANT:
Added Mini-ADR Auto-Capture rules to the Policy Handbook, wired triggers into Agent-Contract and Playbooks, updated Roadmap (Next), Overview (Dual Intent), Architecture (ADR‑005), and Decision-Log with a dated entry. Also clarified Decision-Log vs. mini-ADRs.

---
Actions:
- Policy-Handbook: new section defining triggers/non-triggers and a per-prompt checklist
- Agent-Contract: guardrail to evaluate auto-capture before finalizing
- Playbooks: steps to evaluate auto-capture after implementation
- Roadmap: add first Next item to design/implement mini-ADR rules
- Overview: add Dual Intent section
- Architecture: add ADR-005
- Decision-Log: add new policy entry