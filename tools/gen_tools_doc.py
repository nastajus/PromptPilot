from pathlib import Path
import re

TOOLS = Path('tools')
OUT = Path('docs/Tools-Guide.md')

def extract_doc(p: Path):
    try:
        text = p.read_text(encoding='utf-8')
    except Exception:
        return None
    m = re.match(r'\s*"""(.*?)"""', text, re.S)
    if m:
        return m.group(1).strip()
    # fallback to first comment lines
    for line in text.splitlines():
        if line.strip().startswith('#'):
            return line.strip('# ').strip()
        if line.strip():
            break
    return None

def main():
    lines = ["# Tools Guide", "", "List of helper scripts under `tools/`.", ""]
    for p in sorted(TOOLS.glob('*.py')):
        if p.name.startswith('__'):
            continue
        doc = extract_doc(p) or 'No description available.'
        lines.append(f"- `{p.name}` — {doc}")
    OUT.write_text("\n".join(lines) + "\n", encoding='utf-8')
    print('Updated', OUT)

if __name__ == '__main__':
    main()
"""
Generate docs/Tools-Guide.md from module-level docstrings.

Scans `tools/` for Python files and extracts the first module docstring or
top comment to produce a human-facing summary of utilities.
"""
