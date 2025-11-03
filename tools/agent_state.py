"""
Agent State toggles manager.

Reads/writes `docs/ai/policy/agent_state.json` and prints or updates
toggle values that control assistant behaviors (e.g., auto_propose_roadmap,
transcript enforcement, status printing).
"""
import argparse
import json
from pathlib import Path

STATE_PATH = Path('docs/ai/policy/agent_state.json')

def load_state():
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding='utf-8'))
    return {}

def save_state(state):
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding='utf-8')

def print_state(state):
    print('Agent State (toggles):')
    for k in sorted(state.keys()):
        print(f"- {k}: {state[k]}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--print', action='store_true', dest='do_print')
    ap.add_argument('--set', nargs=2, metavar=('KEY','VALUE'))
    args = ap.parse_args()
    state = load_state()
    if args.set:
        key, val = args.set
        # try to parse booleans/ints
        if val.lower() in ('true','false'):
            val = val.lower() == 'true'
        else:
            try:
                val = int(val)
            except Exception:
                pass
        state[key] = val
        save_state(state)
    if args.do_print or not args.set:
        print_state(state)

if __name__ == '__main__':
    main()
"""
Agent State toggles manager.

Reads/writes `docs/ai/policy/agent_state.json` and prints or updates
toggle values that control assistant behaviors (e.g., auto_propose_roadmap,
transcript enforcement, status printing). Use:

- Print: `python tools/agent_state.py --print`
- Set:   `python tools/agent_state.py --set <KEY> <VALUE>`

Values parse booleans (true/false) and integers; everything else stays string.
"""
