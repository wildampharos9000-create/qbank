#!/usr/bin/env python3
"""Rasterize PDF pages to PNG so you can visually inspect layout before extracting.

Usage:
    python render_pages.py source.pdf --pages 1,2,5 --dpi 200 --out ./preview
If --pages is omitted, renders the first 4 pages.
"""
import argparse, os, sys

def main():
    ap = argparse.ArgumentParser(description="Rasterize PDF pages to PNG for inspection.")
    ap.add_argument("pdf")
    ap.add_argument("--pages", help="comma-separated 1-based page numbers, e.g. 1,2,5")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--out", default="./preview")
    a = ap.parse_args()
    try:
        import fitz  # PyMuPDF
    except ImportError:
        sys.exit("PyMuPDF not installed: pip install pymupdf --break-system-packages")
    os.makedirs(a.out, exist_ok=True)
    doc = fitz.open(a.pdf)
    if a.pages:
        pages = [int(p) - 1 for p in a.pages.split(",")]
    else:
        pages = list(range(min(4, doc.page_count)))
    zoom = a.dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)
    for i in pages:
        if i < 0 or i >= doc.page_count:
            print(f"skip page {i+1}: out of range"); continue
        pix = doc[i].get_pixmap(matrix=mat)
        path = os.path.join(a.out, f"page_{i+1:03d}.png")
        pix.save(path)
        print(f"wrote {path}  ({pix.width}x{pix.height})")

if __name__ == "__main__":
    main()
