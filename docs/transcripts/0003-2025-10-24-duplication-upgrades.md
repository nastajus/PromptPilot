Date: 2025-10-24
Index: 0003

Title: Duplication upgrades

USER:
i like the name PromptPilot, let's go with that.


i'd like to establish a very clear separation of an ongoing goal: i want to decouple as much as possible the sample project from the driving prompting system. i'm still figuring out what a good structure will be, but i'm approaching the idea of a kind of duplicate.  

but i want to concurrently develop the prompt system, while also developing the sample project. what i'm imagining is the duplication of the prompt system folder structure. so at the top level, it looks the same as you proposed

root repo (primary) 
   framework/ 
   app/ 
   README.md (a top readme)

However we'd modify the structure that moving forward such that app contains an instance of the framework.  
root repo (primary) 
   framework/ 
   app/ 
   app/framework
   README.md (a top readme)

this way i think we can establish a flow for how modifications to the primarily-in-development framework system are isolated from a sample project that inherits the framework, and has controlled ways of upgrading to newer versions of the framework developed at the root. 

so given this new structured intent, i can see some problems to fix with the current layout.  some files read as agnostic, such as submodule-guide, whereas others, whereas the  root level readme is mixed, containing both references to the framework project in an agnostic way (eg  app/                 # your application code) but later in the phase plan states very much specifically an explicit app (eg Phase 2: apply it while building the Emotion Wheel sample app, iterating both docs and product as we go).  this mixing of purposes needs to be strongly separated. 

the transcripts at present seem like a special case. take 0002-2025-10-24-submodule-structure.md, it's supposed to capture all my prompt details to you, as i concurrently develop both projects simulatenously through you. so it makes sense that this mention both the emotion wheel alongside the now-called promptpilot.  also it would violate an intended rule to capture verbatim all transcripts. however in the long run, each of these two projects would ideally be released separately, and in that eventual regard they'd need two distinct histories. i'm as yet undecided whether it makes sense to keep the verbatim records released.  at the very least, i'm sure i want a division of bugs, features, architectures, overview, roadmap. bugs with promptpilot, should be clearly associatable with prompt pilot. bugs with the sample project, should be clearly in the sample project history. 

for now, i need your advice. i want to keep it simple by having a single transcript history source. but i just proposed a duplication setup.  i'm unsure how to maintain this without getting myself confused. i need some way to protect/or fallback to something simple. for the time being, let's keep a single source of truth, that is the transcript logs, let's keep everything associated with just the promptpilot folder structure. 
i also need your guidance how to manage an upgrade. suppose a new version of this prompt pilot is developed, i'd then want some sort of gate or trigger or prompt i can perform, to initiate updating the app's copy, and handle any migration issues. i have no idea how to design this, so i'm entirely reliant on you for an approach implementation. 

i'd like to begin having series of logical commits. as i'm inexperienced/rusty with how to setup submodules properly, i need you to manage all that. i have a github we can connect it to into private repos for the time being. if you're able to make the commits successully, i'd like to then move onto splitting the filesystem into two main projects as described earlier. if you have established a robust change management strategy for how to manage upgrading instance copies  of the promptpilot, i'd like to then proceed with updating splitting the files accordingly. but if you need feedback from me first, it can wait.

i'd like you propose a way to manage these distinct projects concurrently, minimizing confusion, giving advice to me the user, which would later be for the general public if they were to use this promptpilot project themselves. 

give me some next steps. also, i do want a transcript saved of this prompt as well, but i'm second-guessing or doubting you'll do it, without my saying so. can you give me any advice how i can predict your next actions, when i reference previous prompts? like i guess there's a previous prompt history in vscode codex that i'm typing now, and there's several files that are suppoesd to contain instructions for you. i'm not really clear which sources you'll use. perhaps you can make a list, and maintain it in one of the documents of the prompt pilot half. 

ok go. show me what you got.

ASSISTANT:
Renamed the framework to PromptPilot, refined the submodule/duplication approach, added an upgrade plan and a sources-of-truth doc, and saved your latest prompt as a transcript.

What Changed
- Rebrand: Updated names to PromptPilot across docs and guides.
- Duplication pattern: Documented app-level `app/framework/` instance and how to upgrade it.
- Upgrades: Added `docs/Upgrades.md` and `tools/sync_instance.py` for gated upgrades (dry-run, migrate, apply).
- Sources/precedence: Added `docs/ai/Sources.md` and precedence section in `docs/ai/Agent-Contract.md`.
- Transcripts: Logged your latest prompt in `docs/transcripts/0003-2025-10-24-duplication-upgrades.md`. Kept single-source-of-truth transcripts within PromptPilot, as requested.
- Clean separation: Removed sample-app specifics from framework docs (kept generic references to “sample app”).

Recommended Structure
- App repo (primary)
  - `framework/` — submodule → PromptPilot (active dev or tracking main)
  - `app/` — your application code
  - `app/framework/` — PromptPilot instance for the app
    - Submodule pinned to a release tag (recommended), or
    - Vendored copy kept in sync via `tools/sync_instance.py`
  - App’s own README/CHANGELOG/etc.

Upgrade Flow
- Preferred: submodule in `app/framework/` pinned to a PromptPilot tag.
  - To upgrade: bump to a newer tag, review `docs/CHANGELOG.md`, test, commit with `chore(app): upgrade framework to vX.Y.Z`.
- Alternative (vendored): use `tools/sync_instance.py` from the app repo root:
  - Dry-run: `python framework/tools/sync_instance.py framework app/framework`
  - Apply: add `--apply` when ready
  - Follow `docs/Upgrades.md` migration checklist and retest.

Prompt Targeting & Predictability
- Shorthand prefixes:
  - `[fw]` → operate only in PromptPilot (framework)
  - `[app]` → operate only in the app
- Auto-inference if no prefix:
  - Mentions `framework/`, guardrails, playbooks, agent docs → framework
  - Mentions app files/features/UX → app
  - Ambiguous → I’ll ask
- Instruction sources order: prompt → AGENTS.md → Working-Agreements → Playbooks & Agent-Contract → repo docs (Submodule-Guide, Upgrades) → recent transcript. See `docs/ai/Sources.md`.

Concurrency Guidance
- Keep all transcripts centralized in PromptPilot for now.
- Use conventional commits with area tags: `feat(fw):`, `fix(app):`, etc.
- Keep app’s own `CHANGELOG.md`, `Roadmap.md`, etc., separate from PromptPilot’s.
- For cross-cutting work, split commits where feasible; otherwise reference both areas in the body and transcript link.

Next Steps
- Confirm you want to proceed with subtree for both `framework/` and the optional `app/framework/` instance.
- If yes, I can:
  - Scaffold a minimal app folder using `tools/scaffold_app.py <target-app-repo>`.
  - Provide exact commands to wire PromptPilot via subtree into that app.
  - Tag PromptPilot (e.g., `v0.1.0`) so you can pin `app/framework` to a stable point.