# Instruction Sources

Order of precedence (see Agent-Contract for details):

1) Current user prompt
2) AGENTS.md files in-scope (if present)
3) [docs/Working-Agreements.md](../Working-Agreements.md)
4) [docs/ai/Playbooks.md](Playbooks.md) and [docs/ai/Agent-Contract.md](Agent-Contract.md)
5) Repo structure and docs (e.g., [docs/Integration-Guide.md](../Integration-Guide.md), [docs/Upgrades.md](../Upgrades.md))
6) Recent transcript context for the same thread

Notes
- Always ask if ambiguity remains.
- Prefer smallest coherent change that satisfies the prompt.
