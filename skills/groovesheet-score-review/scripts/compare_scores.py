#!/usr/bin/env python3
"""Compare two versions of a score bar by bar and say what changed in musical terms.

Reads MusicXML, MXL, MIDI or ABC (music21). For every bar of every part: notes added and removed (by pitch and
beat), plus key, time signature and bar length changes, and bars whose notes do not fill the time signature.
Use it after an edit (transpose, simplify, a hand correction) to prove only the intended bars changed.
Never writes its inputs.

  python3 scripts/compare_scores.py original.musicxml edited.musicxml
  python3 scripts/compare_scores.py original.musicxml edited.musicxml --part 1 --limit 20
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

LIMIT = 12


def load(path: Path):
    from music21 import converter  # noqa: PLC0415 heavy, needed only here

    if not path.is_file():
        raise SystemExit(f"No such file: {path}")
    score = converter.parse(str(path))
    return score if hasattr(score, "parts") and score.parts else score.makeMeasures()


def bar_notes(measure) -> Counter:
    """Each sounding pitch as 'beat:pitch', counted, so repeated notes are not lost."""
    out: Counter = Counter()
    for n in measure.recurse().notes:
        beat = round(float(n.offset) + 1, 3)
        for p in getattr(n, "pitches", ()):
            out[f"{beat:g}:{p.nameWithOctave}"] += 1
    return out


def bar_facts(measure) -> dict:
    ts = measure.timeSignature or measure.getContextByClass("TimeSignature")
    ks = measure.keySignature or measure.getContextByClass("KeySignature")
    expected = float(ts.barDuration.quarterLength) if ts else None
    filled = float(measure.highestTime)
    return {
        "time": ts.ratioString if ts else None,
        "key_sharps": ks.sharps if ks else None,
        "quarters": round(filled, 4),
        "underfull": expected is not None and filled < expected - 1e-6,
        "overfull": expected is not None and filled > expected + 1e-6,
    }


def part_bars(part) -> dict:
    return {m.number: m for m in part.getElementsByClass("Measure")}


def compare_part(a, b, limit: int) -> dict:
    bars_a, bars_b = part_bars(a), part_bars(b)
    changed, fill = [], []
    for number in sorted(bars_a.keys() | bars_b.keys()):
        ma, mb = bars_a.get(number), bars_b.get(number)
        if ma is None or mb is None:
            changed.append({"bar": number, "change": "bar added" if ma is None else "bar removed"})
            continue
        na, nb = bar_notes(ma), bar_notes(mb)
        fa, fb = bar_facts(ma), bar_facts(mb)
        entry = {"bar": number}
        if na != nb:
            entry["removed"] = sorted((na - nb).elements())[:limit]
            entry["added"] = sorted((nb - na).elements())[:limit]
        for field in ("time", "key_sharps"):
            if fa[field] != fb[field]:
                entry[field] = [fa[field], fb[field]]
        if len(entry) > 1:
            changed.append(entry)
        if fb["underfull"] or fb["overfull"]:
            fill.append({"bar": number, "quarters": fb["quarters"], "time": fb["time"],
                         "problem": "overfull" if fb["overfull"] else "underfull"})
    return {
        "bars_before": len(bars_a),
        "bars_after": len(bars_b),
        "bars_changed": len(changed),
        "changes": changed[:limit],
        "more_changes": max(0, len(changed) - limit),
        "bad_bar_lengths_after": fill[:limit],
    }


def compare(before: Path, after: Path, part: int | None = None, limit: int = LIMIT) -> dict:
    a, b = load(before), load(after)
    pa, pb = list(a.parts), list(b.parts)
    result = {"before": before.name, "after": after.name, "parts_before": len(pa), "parts_after": len(pb),
              "parts": []}
    indexes = [part - 1] if part else range(min(len(pa), len(pb)))
    for i in indexes:
        if i >= len(pa) or i >= len(pb):
            raise SystemExit(f"Part {i + 1} is missing from one of the files")
        name = pb[i].partName or pa[i].partName or f"Part {i + 1}"
        result["parts"].append({"part": i + 1, "name": name, **compare_part(pa[i], pb[i], limit)})
    result["identical_notes"] = all(p["bars_changed"] == 0 for p in result["parts"]) and len(pa) == len(pb)
    return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--part", type=int, help="compare only this part (1 = first)")
    parser.add_argument("--limit", type=int, default=LIMIT, help="most bars and notes listed (default 12)")
    args = parser.parse_args(argv)
    print(json.dumps(compare(args.before, args.after, args.part, args.limit), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
