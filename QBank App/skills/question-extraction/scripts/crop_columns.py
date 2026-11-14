#!/usr/bin/env python3
"""Split two-column pages at their detected gutter into left/right crops.

For each page: if two-column, emit page_NNN_L.png and page_NNN_R.png cropped at
the gutter (with a small margin). If single-column, emit page_NNN.png whole.
Extract each crop independently, then concatenate LEFT-then-RIGHT per page so
reading order is preserved. Also dumps the page's text layer per column when one
exists (digital PDFs), which is more reliable than OCR.

Usage:
    python crop_columns.py source.pdf --out ./columns
"""
import argparse, os, sys
from detect_gutter import page_gutter

def main():
    ap = argparse.ArgumentParser(description="Crop two-column pages at the gutter.")
    ap.add_argument("pdf")
    ap.add_argument("--out", default="./columns")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--margin", type=float, default=0.01,
                    help="fraction of width trimmed around the gutter")
    a = ap.parse_args()
    try:
        import fitz
    except ImportError:
        sys.exit("PyMuPDF not installed: pip install pymupdf numpy --break-system-packages")
    os.makedirs(a.out, exist_ok=True)
    doc = fitz.open(a.pdf)
    zoom = a.dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)
    for i in range(doc.page_count):
        page = doc[i]
        g = page_gutter(page)
        rect = page.rect
        if g is None:
            pix = page.get_pixmap(matrix=mat)
            pix.save(os.path.join(a.out, f"page_{i+1:03d}.png"))
            txt = page.get_text().strip()
            if txt:
                open(os.path.join(a.out, f"page_{i+1:03d}.txt"), "w").write(txt)
            print(f"page {i+1}: single-column")
            continue
        gx = g * rect.width
        m = a.margin * rect.width
        left = fitz.Rect(rect.x0, rect.y0, gx - m, rect.y1)
        right = fitz.Rect(gx + m, rect.y0, rect.x1, rect.y1)
        for tag, clip in (("L", left), ("R", right)):
            pix = page.get_pixmap(matrix=mat, clip=clip)
            pix.save(os.path.join(a.out, f"page_{i+1:03d}_{tag}.png"))
            txt = page.get_text(clip=clip).strip()
            if txt:
                open(os.path.join(a.out, f"page_{i+1:03d}_{tag}.txt"), "w").write(txt)
        print(f"page {i+1}: two-column -> L,R crops")

if __name__ == "__main__":
    main()
