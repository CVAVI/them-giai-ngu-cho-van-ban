#!/usr/bin/env python3
"""Round-trip paragraph text between a .docx file and a JSON file for annotation.

Usage:
    python annotate_docx.py extract <input.docx> <paragraphs.json>
    python annotate_docx.py apply <input.docx> <paragraphs.json> <output.docx>
"""
import argparse
import json
import sys
from pathlib import Path


def cmd_extract(args):
    from docx import Document

    doc = Document(args.input)
    paragraphs = [{"index": i, "text": p.text} for i, p in enumerate(doc.paragraphs)]
    Path(args.output).write_text(
        json.dumps(paragraphs, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Extracted {len(paragraphs)} paragraphs to {args.output}")


def cmd_apply(args):
    from docx import Document

    doc = Document(args.input)
    annotated = json.loads(Path(args.annotated).read_text(encoding="utf-8"))
    by_index = {item["index"]: item["text"] for item in annotated}

    changed = 0
    for i, p in enumerate(doc.paragraphs):
        if i not in by_index or by_index[i] == p.text:
            continue
        new_text = by_index[i]
        if not p.runs:
            p.add_run(new_text)
        else:
            p.runs[0].text = new_text
            for run in p.runs[1:]:
                run.text = ""
        changed += 1

    doc.save(args.output)
    print(f"Updated {changed} paragraphs, saved to {args.output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_extract = sub.add_parser("extract", help="Extract paragraph text from a .docx into JSON")
    p_extract.add_argument("input")
    p_extract.add_argument("output")
    p_extract.set_defaults(func=cmd_extract)

    p_apply = sub.add_parser("apply", help="Write annotated paragraph text into a copy of the .docx")
    p_apply.add_argument("input")
    p_apply.add_argument("annotated")
    p_apply.add_argument("output")
    p_apply.set_defaults(func=cmd_apply)

    args = parser.parse_args()
    try:
        args.func(args)
    except ImportError:
        print("Missing dependency: run `pip install python-docx` first.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
