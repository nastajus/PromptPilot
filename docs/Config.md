# Config

Optional configuration for PromptPilot tools.

## Timezone

Transcript filenames should reflect your local date. Configure timezone via either environment or a JSON file:

- Env var: `PROMPTPILOT_TZ` (e.g., `America/New_York`)
- File: `docs/config.json` with `{ "timezone": "America/New_York" }`

If unset, local system time is used.

