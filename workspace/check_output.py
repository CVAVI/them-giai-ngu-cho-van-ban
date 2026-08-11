#!/usr/bin/env python3
"""Programmatic grading helper for them-giai-ngu-cho-van-ban eval outputs.

Checks two things automatically:
1. preserves_original: stripping all "(...)" groups from the output reproduces
   the original text (whitespace-normalized) -- i.e. nothing besides glosses
   was added/removed/reordered.
2. glosses_terms: each expected English term is immediately followed by a
   "(...)" gloss somewhere in the output.

Usage:
    python check_output.py --original <path> --output <path> [--docx] --terms term1,term2,...
"""
import argparse
import json
import re


def read_text(path, is_docx=None):
    if is_docx is None:
        is_docx = path.lower().endswith(".docx")
    if is_docx:
        from docx import Document

        doc = Document(path)
        return "\n".join(p.text for p in doc.paragraphs)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def normalize(s):
    return re.sub(r"\s+", " ", s).strip()


def strip_glosses(s):
    return re.sub(r"\s?\([^()]*\)", "", s)


def check_preserves_original(original, output):
    stripped = normalize(strip_glosses(output))
    orig_norm = normalize(original)
    passed = stripped == orig_norm
    evidence = (
        "OK: output minus all (...) groups matches original exactly."
        if passed
        else f"MISMATCH.\n--- original (normalized) ---\n{orig_norm}\n--- output minus glosses (normalized) ---\n{stripped}"
    )
    return passed, evidence


def check_glosses_terms(output, terms):
    results = {}
    for term in terms:
        pattern = re.compile(re.escape(term) + r"[.,;:!?]?\s*\([^()]*\)", re.IGNORECASE)
        results[term] = bool(pattern.search(output))
    passed = all(results.values())
    missing = [t for t, ok in results.items() if not ok]
    evidence = "All terms glossed." if passed else f"Missing gloss for: {', '.join(missing)}"
    return passed, evidence, results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--docx", action="store_true", help="Treat --output as a .docx file")
    parser.add_argument("--terms", required=True, help="Comma-separated list of expected English terms")
    args = parser.parse_args()

    original_text = read_text(args.original)
    output_text = read_text(args.output, is_docx=args.docx)
    terms = [t.strip() for t in args.terms.split(",") if t.strip()]

    preserves_passed, preserves_evidence = check_preserves_original(original_text, output_text)
    glosses_passed, glosses_evidence, per_term = check_glosses_terms(output_text, terms)

    result = {
        "expectations": [
            {
                "text": "Nội dung gốc được giữ nguyên 100% (chỉ thêm phần chú thích trong ngoặc)",
                "passed": preserves_passed,
                "evidence": preserves_evidence,
            },
            {
                "text": f"Tất cả {len(terms)} thuật ngữ tiếng Anh đều có chú thích nghĩa tiếng Việt trong ngoặc ngay sau",
                "passed": glosses_passed,
                "evidence": glosses_evidence,
            },
        ],
        "per_term": per_term,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
