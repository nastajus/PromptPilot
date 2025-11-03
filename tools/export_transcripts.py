"""Transcript exporter to DOCX with left/right alignment.

Reads transcript Markdown files (alternating USER/ASSISTANT blocks) and
writes .docx files with role-aligned paragraphs for easier reading."""
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except Exception as e:
    print("Missing dependency: python-docx. Install with: pip install python-docx", file=sys.stderr)
    raise


def parse_messages(text: str):
    # Alternating parser; accepts 'User:'/'Assistant:' or 'USER:'/'ASSISTANT:' (case-insensitive)
    blocks = []
    current_role = None
    current_lines = []
    for line in text.splitlines():
        token = line.strip().rstrip(':').lower()
        if token == "user":
            if current_role and current_lines:
                blocks.append((current_role, "\n".join(current_lines).strip()))
            current_role = "User"
            current_lines = []
        elif token == "assistant":
            if current_role and current_lines:
                blocks.append((current_role, "\n".join(current_lines).strip()))
            current_role = "Assistant"
            current_lines = []
        else:
            current_lines.append(line)
    if current_role and current_lines:
        blocks.append((current_role, "\n".join(current_lines).strip()))
    return blocks


def export_md_to_docx(md_path: Path, out_path: Path):
    text = md_path.read_text(encoding="utf-8")
    doc = Document()
    doc.styles['Normal'].font.name = 'Calibri'
    doc.styles['Normal'].font.size = Pt(11)

    doc.add_heading(md_path.stem, level=1)
    for role, content in parse_messages(text):
        p = doc.add_paragraph()
        run = p.add_run(f"{role.upper()}: \n{content}\n")
        if role.lower() == "user":
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))


def main():
    if len(sys.argv) != 3:
        print("Usage: python tools/export_transcripts.py <src_dir> <out_dir>")
        sys.exit(1)
    src_dir = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    md_files = sorted(src_dir.glob("*.md"))
    if not md_files:
        print(f"No markdown transcripts found in {src_dir}")
        return
    for md in md_files:
        out = out_dir / (md.stem + ".docx")
        export_md_to_docx(md, out)
        print(f"Exported {md.name} -> {out}")


if __name__ == "__main__":
    main()
"""
Transcript exporter to DOCX with left/right alignment.

Reads transcript Markdown files (alternating USER/ASSISTANT blocks) and
writes .docx files with role-aligned paragraphs for easier reading.
Usage: `python tools/export_transcripts.py <src_dir> <out_dir>`
"""
