# Prompting Guide

## Minimal Prompt Structure
- Intent: what outcome you want
- Scope: files/areas affected (if known)
- Constraints: performance, UX, dependencies
- Acceptance: how we’ll validate it’s done

Example
```
Intent: Add a dark mode toggle.
Scope: UI header + global styles.
Constraints: No new packages; prefers CSS variables.
Acceptance: Toggle persists; all pages readable.
```

## Tags (optional)
- [type]: feature | bug | refactor | docs | research
- [priority]: P0–P3
- [risk]: low | med | high

Auto-detection
- If the prompt changes PromptPilot’s structure, rules, or docs/tools, it is treated as `[type: refactor]` and triggers framework refactor playbook and logging.
