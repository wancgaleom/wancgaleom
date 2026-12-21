"""Convert Thai or multilingual CSV cues to validated UTF-8 SubRip."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
import sys


def milliseconds(value):
    number = Decimal(value)
    if not number.is_finite() or number < 0 or number > 359999:
        raise ValueError("invalid seconds")
    return int((number * 1000).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def stamp(ms):
    s, m = divmod(ms, 1000)
    h, s = divmod(s, 3600)
    minute, s = divmod(s, 60)
    return f"{h:02}:{minute:02}:{s:02},{m:03}"


def convert(source, target, duration):
    limit = milliseconds(duration)
    end = 0
    blocks = []
    with source.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f, strict=True)
        if rows.fieldnames != ["start", "end", "text"]:
            raise ValueError("expected start,end,text")
        for i, row in enumerate(rows, 1):
            if None in row or None in row.values():
                raise ValueError(f"cue {i}: malformed CSV")
            a, b = map(milliseconds, (row["start"], row["end"]))
            lines = [s.strip() for s in row["text"].strip().splitlines()]
            if not lines or len(lines) > 2 or not all(lines):
                raise ValueError(f"cue {i}: use one or two nonempty lines")
            if a < end or b <= a or b > limit:
                raise ValueError(f"cue {i}: overlap, reversed or beyond duration")
            if b - a < 650 or a - end > 1500:
                print(f"Review pacing at cue {i}", file=sys.stderr)
            blocks.append("\n".join([str(i), stamp(a) + " --> " + stamp(b), *lines]))
            end = b
    if not blocks:
        raise ValueError("no captions")
    if limit - end > 1500:
        print("Review tail after final cue", file=sys.stderr)
    with target.open("x", encoding="utf-8-sig") as f:
        f.write("\n\n".join(blocks) + "\n\n")
    print(f"{len(blocks)} cues, last end {stamp(end)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--duration", required=True, help="video length in seconds")
    args = parser.parse_args()
    try:
        convert(args.source, args.target, args.duration)
    except (OSError, ValueError, InvalidOperation, csv.Error) as exc:
        parser.error(str(exc))
