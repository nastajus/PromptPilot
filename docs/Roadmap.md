# Roadmap

Single backlog: Now / Next / Later / Done.

## Now
- Decide final layout for `framework/` (PromptPilot), `app/`, and `app/framework` instance
- Confirm git strategy: subtree for `framework/` and instance; define reference/tag policy
- Define and document upgrade path from root framework → app instance

## Next
- Design and implement automatic mini-ADR rules for PromptPilot changes
- Bootstrap sample app scaffold (hello world) and add PromptPilot via subtree
- Draft migration checklist templates for upgrades

## Later
- Promote PromptPilot to a reusable template
- Add optional automation (pre-commit hooks, transcript indexer)
- Finalize minimal docs and playbooks (carried over)
- Stand up transcript logging and export path (carried over)
- Choose stack and scope for the sample app (carried over)
- Bootstrap app and wire CI basics (carried over)
- Extract docs into a reusable template repo (carried over)

## Done
- ~~Stand up transcript logging and export path~~
- ~~Add Integration-Guide and subtree guidance~~
- ~~Add Policy Handbook consolidating operating policies~~
- ~~Add link audit tools and policies~~

## Milestones (draft)
- M1: Framework ready (Phase 1 complete)
- M2: Placeholder “Test Driver” app created and driven end-to-end by PromptPilot (Phase 2 base)
- M3: Template repo published and reused
