#!/usr/bin/env python3
"""Repair Gemini underscore-to-asterisk subscript corruption inside LaTeX math spans.

Example fixes:
  M*{\\text{air}}   -> M_{\\text{air}}
  \\log*{10}         -> \\log_{10}
  \\text{CO}*2       -> \\text{CO}_2
  T*\\infty          -> T_\\infty
  \\mathbf{Z}*L      -> \\mathbf{Z}_L

Leaves legitimate uses alone: ^*, ^{*}, \\ast, \\star, and spaced multiplication (a * b).
"""
import argparse
import glob
import os
import re
import sys

# Matches a corrupted subscript asterisk right after a math atom (not after ^ or whitespace)
# and right before {, digit, letter, or backslash command (not whitespace, ^, ), =, +).
CORRUPT_SUB_RE = re.compile(
    r"(?<!\^)(?<!\{)(?<!\\)(?<=[A-Za-z0-9}\])'|])\*(?=\{|[A-Za-z0-9]|\\[A-Za-z]+)"
)


def fix_math_segment(tex):
    """Replace corrupted subscript '*' with '_' inside a single math span."""
    # Protect legitimate ^*, ^{*}, \ast, \star, and trailing conjugation *
    # Also avoid touching spaced multiplication (handled by lookbehind/lookahead).
    def repl(m):
        return "_"

    # Keep \frac{...}{...} and everything else intact; only replace matches of CORRUPT_SUB_RE
    # Guard against `a*b` where * follows a closing brace of ^ (not possible since lookbehind checks not `^`,
    # but check full context for `^*`).
    out = []
    pos = 0
    for m in CORRUPT_SUB_RE.finditer(tex):
        idx = m.start()
        # Extra guard: if preceded by `^\` or `^*` or `{` -> already excluded
        out.append(tex[pos:idx])
        out.append("_")
        pos = m.end()
    out.append(tex[pos:])
    return "".join(out)


def fix_markdown(text):
    """Scan markdown preserving fenced code blocks, fixing $...$ and $$...$$ spans."""
    lines = text.split("\n")
    in_code = False
    in_display = False
    total_fixes = 0
    out_lines = []

    for ln in lines:
        if ln.strip().startswith("```"):
            in_code = not in_code
            out_lines.append(ln)
            continue
        if in_code:
            out_lines.append(ln)
            continue

        # Handle display math $$...$$ (multi-line or single-line)
        if in_display:
            if "$$" in ln:
                before, after = ln.split("$$", 1)
                fixed_b = fix_math_segment(before)
                if fixed_b != before:
                    total_fixes += sum(1 for a, b in zip(before, fixed_b) if a != b)
                in_display = False
                out_lines.append(fixed_b + "$$" + fix_inline_line(after)[0])
                total_fixes += fix_inline_line(after)[1]
            else:
                fixed = fix_math_segment(ln)
                if fixed != ln:
                    total_fixes += sum(1 for a, b in zip(ln, fixed) if a != b)
                out_lines.append(fixed)
            continue

        new_ln, fixes, opened_display = process_line(ln)
        in_display = opened_display
        total_fixes += fixes
        out_lines.append(new_ln)

    return "\n".join(out_lines), total_fixes


def fix_inline_line(segment):
    """Fix inline $...$ spans within a single non-display segment."""
    # Temporarily replace escaped \$
    token = "\x00ESCDOLLAR\x00"
    s = segment.replace("\\$", token)
    parts = s.split("$")
    if len(parts) < 3:
        return segment, 0
    fixes = 0
    for i in range(1, len(parts), 2):
        # Only rewrite if closing $ exists (odd index with following even index)
        if i + 1 < len(parts):
            orig = parts[i]
            fixed = fix_math_segment(orig)
            if fixed != orig:
                fixes += sum(1 for a, b in zip(orig, fixed) if a != b)
                parts[i] = fixed
    return "$".join(parts).replace(token, "\\$"), fixes


def process_line(ln):
    """Handle lines containing zero, one, or multiple $$ blocks plus inline $...$."""
    out = []
    pos = 0
    fixes = 0
    in_display = False
    while pos < len(ln):
        if not in_display:
            d_idx = ln.find("$$", pos)
            if d_idx == -1:
                seg, f = fix_inline_line(ln[pos:])
                out.append(seg)
                fixes += f
                break
            # Ignore escaped \$$
            if d_idx > 0 and ln[d_idx - 1] == "\\":
                seg, f = fix_inline_line(ln[pos:d_idx + 2])
                out.append(seg)
                fixes += f
                pos = d_idx + 2
                continue
            seg, f = fix_inline_line(ln[pos:d_idx])
            out.append(seg)
            fixes += f
            out.append("$$")
            pos = d_idx + 2
            in_display = True
        else:
            d_idx = ln.find("$$", pos)
            if d_idx == -1:
                seg = fix_math_segment(ln[pos:])
                if seg != ln[pos:]:
                    fixes += sum(1 for a, b in zip(ln[pos:], seg) if a != b)
                out.append(seg)
                break
            seg = fix_math_segment(ln[pos:d_idx])
            if seg != ln[pos:d_idx]:
                fixes += sum(1 for a, b in zip(ln[pos:d_idx], seg) if a != b)
            out.append(seg)
            out.append("$$")
            pos = d_idx + 2
            in_display = False
    return "".join(out), fixes, in_display


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default="QBank App/study")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    files = [
        f for f in glob.glob(os.path.join(args.root, "**", "*.md"), recursive=True)
        if "/_Archive/" not in f.replace(os.sep, "/")
    ]
    changed_files = 0
    total_fixes = 0
    for fp in sorted(files):
        txt = open(fp, encoding="utf-8").read()
        new_txt, n = fix_markdown(txt)
        if n > 0:
            changed_files += 1
            total_fixes += n
            if not args.dry_run:
                with open(fp, "w", encoding="utf-8", newline="\n") as out:
                    out.write(new_txt)
    mode = "DRY RUN: would fix" if args.dry_run else "Fixed"
    print(f"{mode} {total_fixes} corrupted subscript '*' characters across {changed_files}/{len(files)} file(s).")


if __name__ == "__main__":
    main()
