import sys
import re
from pathlib import Path

"""
Heuristic prompt → Roadmap entry suggester.

Reads a prompt (stdin), classifies a section (Now/Next/Later), suggests a
short title, and prints a ready `roadmap_propose_and_apply.py` command
to insert the item with the correct transcript link.
"""

GOV_HINTS = (
    'agent-contract', 'playbooks', 'working-agreements', 'policy-handbook',
    'upgrades', 'architecture', 'runbook', 'file-structure', 'integration-guide'
)

def classify_section(text: str):
    imperative = bool(re.search(r"\b(add|update|rename|enforce|create|remove|refactor)\b", text, re.I))
    gov = any(h in text.lower() for h in GOV_HINTS)
    if 'later' in text.lower():
        return 'Later'
    if 'next' in text.lower():
        return 'Next'
    if imperative and gov:
        return 'Now'
    return 'Next'

def suggest_title(text: str):
    # crude: first sentence trimmed to 80 chars
    sent = re.split(r'[\.!?]\s', text.strip(), 1)[0]
    return (sent[:77] + '...') if len(sent) > 80 else sent

def main():
    prompt = sys.stdin.read()
    section = classify_section(prompt)
    title = suggest_title(prompt)
    print(f"Section: {section}")
    print(f"Title: {title}")
    print("Link: to be set to the new transcript [000x]")
    print("\nTo apply:")
    print("  python tools/roadmap_propose_and_apply.py --section '" + section + "' --title '" + title.replace("'","\'") + "' --transcript transcripts/NNNN-YYYY-MM-DD-slug.md --apply")

if __name__ == '__main__':
    main()
