"""Mentions policy utilities shared by tools.

Currently supports policy keys in agent_state.json:
- keep_first_and_last_3: always keep the first mention and the last up to 3.
"""
from __future__ import annotations
from pathlib import Path
import json
import re

STATE = Path('docs/ai/policy/agent_state.json')


def load_policy(default: str = 'keep_first_and_last_3') -> str:
    try:
        data = json.loads(STATE.read_text(encoding='utf-8'))
        return data.get('mentions_policy', default)
    except Exception:
        return default


def extract_index(path: str) -> int:
    name = Path(path).name
    m = re.match(r"(\d{4})-", name)
    return int(m.group(1)) if m else -1


def apply_policy(paths: list[str], policy: str | None = None) -> list[str]:
    if not paths:
        return []
    policy = policy or load_policy()
    if policy == 'keep_first_and_last_3':
        pairs = sorted(((extract_index(p), p) for p in paths if p), key=lambda x: x[0])
        if not pairs:
            return []
        first = pairs[0][1]
        last = [p for _, p in pairs[-3:]]
        result = [first] + [p for p in last if p != first]
        order = {p: i for i, p in enumerate(result)}
        return sorted(result, key=lambda p: order[p])
    seen = set()
    out = []
    for p in paths:
        if p and p not in seen:
            seen.add(p)
            out.append(p)
    return out

