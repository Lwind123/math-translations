#!/usr/bin/env python3
"""Assemble Hardy translation/exercise chapter files from chunk files.

Chunks live in {translation,exercises}/sections/chunks/<chapter>-<part>.tex.
Chapter files are written to {translation,exercises}/sections/<chapter>.tex.
Run from this directory:  python3 assemble.py
"""
import glob
import os
import sys

CHAPTERS = ["front"] + [f"ch{i:02d}" for i in range(1, 11)] + ["appendix"]
EXPECTED_CHUNKS = {
    "front": 1, "ch01": 5, "ch02": 4, "ch03": 5, "ch04": 7, "ch05": 4,
    "ch06": 8, "ch07": 7, "ch08": 7, "ch09": 6, "ch10": 5, "appendix": 2,
}


def chunk_sort_key(path):
    name = os.path.basename(path)[:-4]  # strip .tex
    # e.g. ch01-04a -> (ch01, 04, a); front-01 -> (front, 01, '')
    head, _, tail = name.rpartition("-")
    num = "".join(c for c in tail if c.isdigit())
    suffix = "".join(c for c in tail if c.isalpha())
    return (head, int(num) if num else 0, suffix)


def assemble(kind):
    missing = []
    for chapter in CHAPTERS:
        if kind == "exercises" and chapter == "front":
            continue
        pattern = os.path.join(kind, "sections", "chunks", chapter + "-*.tex")
        chunks = sorted(glob.glob(pattern), key=chunk_sort_key)
        if len(chunks) != EXPECTED_CHUNKS[chapter]:
            missing.append(
                f"{kind}/{chapter} ({len(chunks)}/{EXPECTED_CHUNKS[chapter]} chunks)"
            )
            if not chunks:
                continue
        out_path = os.path.join(kind, "sections", chapter + ".tex")
        with open(out_path, "w", encoding="utf-8") as out:
            out.write(f"% Assembled by assemble.py from sections/chunks/{chapter}-*.tex\n")
            out.write("% Edit the chunk files, then re-run assemble.py.\n\n")
            for chunk in chunks:
                out.write(f"% ===== {os.path.basename(chunk)} =====\n")
                with open(chunk, encoding="utf-8") as fh:
                    out.write(fh.read())
                out.write("\n\n")
        print(f"{out_path}: {len(chunks)} chunks")
    return missing


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    missing = assemble("translation") + assemble("exercises")
    if missing:
        print("MISSING:", ", ".join(missing))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
