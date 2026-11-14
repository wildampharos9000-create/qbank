#!/usr/bin/env python3
"""Detect whether a PDF page is two-column and, if so, where the gutter is.

Projects ink density onto the x-axis and looks for a sustained low-density
valley near the page center. Prints, per page, either the gutter x-fraction
(0..1) or "single-column".

Usage:
    python detect_gutter.py source.pdf            # all pages
    python detect_gutter.py source.pdf --page 3   # one page
"""
import argparse, sys
import numpy as np

def page_gutter(page, dpi=150):
    import fitz
    zoom = dpi / 72.0
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=fitz.csGRAY)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    ink = (img < 128).sum(axis=0).astype(float)      # dark pixels per column
    if ink.max() == 0:
        return None
    ink /= ink.max()
    w = len(ink)
    # search the central band 35%-65% for the lowest-density column
    lo, hi = int(0.35 * w), int(0.65 * w)
    band = ink[lo:hi]
    valley_idx = lo + int(np.argmin(band))
    valley_val = ink[valley_idx]
    # left/right halves should both carry real ink for a true two-column page
    left_mass = ink[:valley_idx].mean()
    right_mass = ink[valley_idx:].mean()
    is_two_col = valley_val < 0.06 and left_mass > 0.12 and right_mass > 0.12
    return (valley_idx / w) if is_two_col else None

def main():
    ap = argparse.ArgumentParser(description="Detect two-column gutter position.")
    ap.add_argument("pdf")
    ap.add_argument("--page", type=int, help="1-based page; default all")
    a = ap.parse_args()
    try:
        import fitz
    except ImportError:
        sys.exit("PyMuPDF not installed: pip install pymupdf numpy --break-system-packages")
    doc = fitz.open(a.pdf)
    pages = [a.page - 1] if a.page else range(doc.page_count)
    for i in pages:
        g = page_gutter(doc[i])
        if g is None:
            print(f"page {i+1}: single-column")
        else:
            print(f"page {i+1}: two-column, gutter at x={g:.3f} of width")

if __name__ == "__main__":
    main()
