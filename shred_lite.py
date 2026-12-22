#!/usr/bin/env python3
"""
shred_lite.py - Free open-source English RFP requirement extractor (PDF to CSV).

Extracts sentences containing English mandatory keywords (shall, shall not,
must, must not, is required, are required, mandatory) with source filename
and PDF page citations into a clean CSV file.

Runs 100% locally. Zero cloud uploads. Zero external API calls.

Part of BidShield RFP Shredder Lite (MIT License) by Nano Empire AI.
Need the full 19-column EN/FR Excel compliance matrix template, bilingual
French extraction (doit, obligatoire, devra), imperative triage, severity
scoring, Summary KPI dashboard, and 27-row worked federal example?
See: https://nanoempire-bidshield-store.vercel.app/

Usage:
  python3 shred_lite.py solicitation.pdf -o requirements.csv
  python3 shred_lite.py rfp.pdf sow.pdf -o requirements.csv

Disclaimer: Starter working aid only. Does not OCR scanned image PDFs and can
miss obligations inside complex tables, headers, or clauses incorporated by
reference. Always read the complete solicitation and every amendment.
"""
import argparse
import csv
import os
import re
import sys

try:
    import pdfplumber
    BACKEND = "pdfplumber"
except ImportError:
    pdfplumber = None
    try:
        from pypdf import PdfReader
        BACKEND = "pypdf"
    except ImportError:
        sys.exit(
            "Missing PDF library. Install one of:\n"
            "  pip install pdfplumber   (recommended)\n"
            "  pip install pypdf        (lightweight alternative)"
        )

MANDATORY_RE = re.compile(
    r"\b(shall not|shall|must not|must|is required|are required|mandatory)\b",
    re.I,
)

ABBREVS = re.compile(
    r"\b(e\.g|i\.e|u\.s|no|sec|fig|inc|ltd|corp|co|vs|approx|min|max|est|ref|vol|p|pp)\.$",
    re.I,
)


def extract_pages(pdf_path):
    """Yield (pdf_page_number_1_indexed, text) pairs from a text-based PDF."""
    if pdfplumber is not None:
        with pdfplumber.open(pdf_path) as pdf:
            for idx, page in enumerate(pdf.pages, start=1):
                yield idx, page.extract_text() or ""
    else:
        reader = PdfReader(pdf_path)
        for idx, page in enumerate(reader.pages, start=1):
            yield idx, page.extract_text() or ""


def split_sentences(text):
    """Collapse PDF line wraps into paragraphs and split into rough sentences."""
    cleaned = re.sub(r"[ \t]+", " ", text)
    cleaned = re.sub(r"-\n(?=[a-z])", "", cleaned)
    cleaned = re.sub(r"\n+", " ", cleaned).strip()
    if not cleaned:
        return []

    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\[])", cleaned)
    merged = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if merged and ABBREVS.search(merged[-1]):
            merged[-1] = merged[-1] + " " + part
        else:
            merged.append(part)
    return merged


def classify_keyword(sentence):
    """Return the first matched uppercase keyword category."""
    m = MANDATORY_RE.search(sentence)
    return m.group(1).upper() if m else ""


def shred_pdfs(pdf_paths, min_len=20):
    """Extract mandatory-keyword sentences from one or more PDFs."""
    rows = []
    req_num = 1
    for pdf_path in pdf_paths:
        source_doc = os.path.basename(pdf_path)
        for page_num, text in extract_pages(pdf_path):
            for sentence in split_sentences(text):
                if len(sentence) < min_len:
                    continue
                keyword = classify_keyword(sentence)
                if not keyword:
                    continue
                rows.append({
                    "req_id": f"REQ-{req_num:03d}",
                    "source_doc": source_doc,
                    "pdf_page": page_num,
                    "keyword": keyword,
                    "requirement_text": sentence,
                    "owner": "",
                    "status": "Not started",
                    "response_page": "",
                    "notes": "",
                })
                req_num += 1
    return rows


def write_csv(rows, output_path):
    fieldnames = [
        "req_id",
        "source_doc",
        "pdf_page",
        "keyword",
        "requirement_text",
        "owner",
        "status",
        "response_page",
        "notes",
    ]
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(
        description="Local English RFP requirement extractor (shall/must PDF to CSV)."
    )
    parser.add_argument("pdfs", nargs="+", help="One or more text-based RFP PDF files.")
    parser.add_argument(
        "-o", "--output", default="requirements.csv", help="Output CSV path (default: requirements.csv)."
    )
    parser.add_argument(
        "--min-len", type=int, default=20, help="Minimum sentence length to keep (default: 20 chars)."
    )
    args = parser.parse_args()

    missing = [p for p in args.pdfs if not os.path.isfile(p)]
    if missing:
        sys.exit(f"File not found: {', '.join(missing)}")

    rows = shred_pdfs(args.pdfs, min_len=args.min_len)
    write_csv(rows, args.output)
    print(f"Done ({BACKEND}). Extracted {len(rows)} English requirement lines to {args.output}")


if __name__ == "__main__":
    main()
