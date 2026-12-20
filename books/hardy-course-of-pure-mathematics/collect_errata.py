#!/usr/bin/env python3
"""Collect % ERRATA: comments from chunk files into errata/errata-zh.md.

Also writes errata/errata-entries.txt (numbered, for English translation).
Run from this directory:  python3 collect_errata.py
"""
import glob
import os
import re

CHUNK_ORDER = [
    "front-01",
    "ch01-01", "ch01-02", "ch01-03", "ch01-04a", "ch01-04b",
    "ch02-01", "ch02-02", "ch02-03a", "ch02-03b",
    "ch03-01", "ch03-02", "ch03-03a", "ch03-03b", "ch03-04",
    "ch04-01", "ch04-02", "ch04-03", "ch04-04", "ch04-05", "ch04-06", "ch04-07",
    "ch05-01", "ch05-02", "ch05-03", "ch05-04",
    "ch06-01", "ch06-02", "ch06-03", "ch06-04", "ch06-05", "ch06-06",
    "ch06-07a", "ch06-07b",
    "ch07-01", "ch07-02", "ch07-03", "ch07-04", "ch07-05", "ch07-06a", "ch07-06b",
    "ch08-01", "ch08-02", "ch08-03", "ch08-04", "ch08-05", "ch08-06", "ch08-07",
    "ch09-01", "ch09-02a", "ch09-02b", "ch09-03", "ch09-04a", "ch09-04b",
    "ch10-01", "ch10-02", "ch10-03", "ch10-04", "ch10-05",
    "appendix-01", "appendix-02",
]


def parse_file(path):
    entries = []
    lines = open(path, encoding="utf-8").read().splitlines()
    i = 0
    while i < len(lines):
        if re.match(r"\s*%+\s*ERRATA[:：]", lines[i]):
            buf = [re.sub(r"^\s*%+\s*ERRATA[:：]\s*", "", lines[i])]
            i += 1
            while (
                i < len(lines)
                and re.match(r"\s*%", lines[i])
                and not re.match(r"\s*%+\s*ERRATA", lines[i])
            ):
                buf.append(re.sub(r"^\s*%\s?", "", lines[i]))
                i += 1
            text = " ".join(x.strip() for x in buf).strip()
            text = re.sub(r"\s+", " ", text)
            if text and not text.startswith("无"):
                entries.append(text)
        else:
            i += 1
    return entries


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs("errata", exist_ok=True)
    grouped = []  # (chunk, kind, [entries])
    seen = set()
    total = 0
    for chunk in CHUNK_ORDER:
        for kind in ("translation", "exercises"):
            path = f"{kind}/sections/chunks/{chunk}.tex"
            if not os.path.exists(path):
                continue
            fresh = []
            for entry in parse_file(path):
                key = re.sub(r"\W+", "", entry.lower())
                if key in seen:
                    continue
                seen.add(key)
                fresh.append(entry)
            if fresh:
                grouped.append((chunk, kind, fresh))
                total += len(fresh)

    with open("errata/errata-zh.md", "w", encoding="utf-8") as out:
        out.write("# Hardy《纯数学教程》勘误表（中文）\n\n")
        out.write(
            "底本：G. H. Hardy, *A Course of Pure Mathematics*, 3rd ed. 1921，"
            "Project Gutenberg #38769。以下为翻译与习题解答过程中发现的原书"
            "疑似错误、记号不一致、条件缺失与转录问题；译文原则上照原书"
            "保留并在此注明，个别明显排印错误在译文中改正者亦在此说明。"
            "条目按分块（章-块）顺序排列，`translation` 为译文册发现，"
            "`exercises` 为习题解答册发现。\n\n"
        )
        out.write(f"共 {total} 条。\n")
        n = 0
        for chunk, kind, entries in grouped:
            out.write(f"\n## {chunk}（{kind}）\n\n")
            for entry in entries:
                n += 1
                out.write(f"{n}. {entry}\n")

    with open("errata/errata-entries.txt", "w", encoding="utf-8") as out:
        n = 0
        for chunk, kind, entries in grouped:
            for entry in entries:
                n += 1
                out.write(f"[{n}] ({chunk}/{kind}) {entry}\n")
    print(f"errata entries: {total}")


if __name__ == "__main__":
    main()
