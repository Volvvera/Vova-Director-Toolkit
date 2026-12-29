"""Read-only preflight for Vova Markdown shot tables."""
import argparse
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED = "Shot Duration Narration Description Framing Camera Reference Notes".split()


def compact(s):
    return "".join(s.split())


def check(source, board, target=None):
    columns = None
    ids, words, timeline = set(), [], []
    total = Decimal(0)
    for line_no, line in enumerate(board.splitlines(), 1):
        line = line.strip()
        if not line.startswith("|"):
            columns = None
            continue
        cells = [v.strip() for v in line[1:].removesuffix("|").split("|")]
        if "Shot" in cells and "Narration" in cells:
            if not set(REQUIRED).issubset(cells) or len(set(cells)) != len(cells):
                raise ValueError(f"Line {line_no}: missing or duplicate header")
            columns = cells
            continue
        if not columns or all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if len(cells) != len(columns):
            raise ValueError(f"Line {line_no}: wrong column count")
        row = dict(zip(columns, cells))
        if any(not row[k] for k in REQUIRED):
            raise ValueError(f"Line {line_no}: empty cell; use [No narration] for silence")
        sid = row["Shot"]
        if sid in ids:
            raise ValueError(f"Duplicate shot {sid}")
        ids.add(sid)
        raw = row["Duration"].removesuffix("s").strip()
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", raw) or Decimal(raw) <= 0:
            raise ValueError(f"{sid} duration must be positive in seconds")
        duration = Decimal(raw)
        timeline.append(f"{sid}: {total} -> {total + duration}s" +
                        (" review long take" if duration > 3 else ""))
        total += duration
        if row["Narration"] != "[No narration]":
            words.append(row["Narration"])
    if not ids:
        raise ValueError("No storyboard table found")
    a, b = compact(source), compact("".join(words))
    if a != b:
        i = next((i for i, pair in enumerate(zip(a, b)) if pair[0] != pair[1]), min(len(a), len(b)))
        raise ValueError(f"Narration differs at character {i+1}: source {a[i:i+10]!r} / board {b[i:i+10]!r}")
    if target is not None and total != target:
        raise ValueError(f"Total {total}s, target {target}s")
    return timeline + [f"{len(ids)} shots, {total}s; narration matches: {len(a)} characters including punctuation, excluding whitespace"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("board", type=Path)
    parser.add_argument("--target", type=Decimal)
    args = parser.parse_args()
    try:
        print(*check(args.source.read_text(encoding="utf-8-sig"),
                     args.board.read_text(encoding="utf-8-sig"), args.target), sep="\n")
    except (ValueError, InvalidOperation, OSError) as err:
        sys.exit(str(err))
