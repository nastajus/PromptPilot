Date: 2025-10-25
Index: 0007

Title: Consolidate sources upgrades

USER:
i'm unsure, and have some concerns before proceeding. hold. 
as i review the existing files, i see that sources.md is nearly identical duplicate of a subsection of agent-contract.md.  there's a small amount of extra info in sources. copy this disparity over to agent-contract.md. at this point it seems sources is 100% redundant, and thus confusing to keep. it seems it should eliminated. as well the root level README i think should include this content as well, at an appropriate position. i'd like a policy noted somewhere appropriate that will keep this root level readme updated, when ever the agent-contract source section on Instruction Sources & Precedence is modified. those sections should always match.  

the roadmap now section needs to be updated. right now i'm trying to figure out a good layout structure for framework/ (PromptPilot), app/, and app/framework instance , as well as a good git reference order, as well as a good upgrade path. so far subtree is intended, and an indepedently updatable app/framework instance that pulls from the root framework somehow via git is intended, however i'm still in the process of debating and deciding the final file strcuture layout, and i'd like some policy written somewhere appropriate for controlling  upgrades of the promptpilot.  it seems like you're using upgrades.md for that purpose, if anywhere else inform me. upgrades.md still says submodule when we've selected subtree. update it and search for any other references to submodule and ensure all make sense with a subtree implementation instead.

the policy approach seems haphazard. right now we've introduced a singular changelog-policy file, but i imagine much of what we're saying can be considered policy. i dont' have a clear delineation which of these functions/features we've been discussing should be named with policy or not, it seems ambiguous.  i suppose i'm broadly meaning policy as some kind of controlling behavior, whcih might mean practically anything here. i suppose if we follow the order of precedence in agent contract as the source of behavioral truth to dictate our intertwined behaviours, then i think a policy reference makes sense in there.  so i'm not sure how you're enforcing changlog-policy right now, but it seems to me a good idea to reflect it at an appropriate level in agent-contract precedence section instead.  if you advise differently that this is poor design, please stop and inform me, otherwise proceed.

update changelog appropriately. 
update architecture appropriately. 

ASSISTANT:
Consolidated instruction sources into Agent-Contract, mirrored in README, removed Sources.md; updated Roadmap (layout/git/upgrade decisions), Upgrades (subtree-first), Working-Agreements wording, and Architecture (ADR-003). Updated CHANGELOG Unreleased bullets.

---
Actions:
- Updated Agent-Contract Instruction Sources with notes + sync policy to README
- Added Instruction Sources section to README; removed Sources.md
- Revised Roadmap Now/Next/Later for layout/git/upgrade work
- Updated Upgrades to subtree-first; adjusted commands
- Tweaked Working-Agreements phrasing for subtree/submodule
- Added ADR-003 in Architecture; updated CHANGELOG Unreleased