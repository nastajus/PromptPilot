"""
Generate docs/Tools-Guide.md from module-level docstrings.

Scans `tools/` for Python files and extracts the module docstring using
`ast.get_docstring`. Falls back to the first top-level comment when missing.
"""
import ast
from pathlib import Path

TOOLS = Path('tools')
OUT = Path('docs/Tools-Guide.md')

def extract_doc(p: Path):
    try:
        text = p.read_text(encoding='utf-8')
        mod = ast.parse(text)
        ds = ast.get_docstring(mod)
        if ds:
            return ds.strip()
        # fallback to first comment lines
        for line in text.splitlines():
            if line.strip().startswith('#'):
                return line.strip('# ').strip()
            if line.strip():
                break
    except Exception:
        return None
    return None

def main():
    lines = [
        "# Tools Guide",
        "",
        "Human-facing reference for scripts in `tools/`. Each item links directly to the source file.",
        "",
    ]
    for p in sorted(TOOLS.glob('*.py')):
        if p.name.startswith('__'):
            continue
        doc = extract_doc(p) or 'No description available.'
        lines.append(f"## [{p.name}](../tools/{p.name})")
        lines.append("")
        lines.append(doc)
        lines.append("")
    OUT.write_text("\n".join(lines) + "\n", encoding='utf-8')
    print('Updated', OUT)

if __name__ == '__main__':
    main()
