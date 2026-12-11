#!/usr/bin/env python3
"""GrooveSheet score tools: work on a score file in the chat.

Reads MusicXML (.musicxml, .xml, .mxl), MIDI (.mid, .midi) or ABC (.abc), for
example a MusicXML or MIDI file downloaded from GrooveSheet, and writes a new
file next to it. The original file is never changed.

Commands:
  info      key, time signature, tempo, parts and range
  transpose change the key, by semitones or to a named key
  simplify  make a part easier: no grace notes or ornaments, fewer notes per chord
  chords    name the chord in each bar and write the chord symbols into the score
  jianpu    write the melody as numbered notation (jianpu)
  extract   keep one part
  convert   write the score as MIDI, MusicXML or compressed MusicXML

Every command prints one JSON object on stdout.

Needs music21 (pip install music21).
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

try:
    from music21 import (
        chord,
        converter,
        harmony,
        interval,
        key,
        meter,
        note,
        pitch,
        stream,
        tempo,
    )
except ImportError:  # pragma: no cover
    print(json.dumps({"ok": False, "error": "music21 is not installed. Run: pip install music21"}))
    sys.exit(2)


WRITE_FORMATS = {"musicxml": ".musicxml", "mxl": ".mxl", "midi": ".mid"}

CHORD_TEMPLATES = {
    "": (0, 4, 7),
    "m": (0, 3, 7),
    "7": (0, 4, 7, 10),
    "maj7": (0, 4, 7, 11),
    "m7": (0, 3, 7, 10),
    "dim": (0, 3, 6),
    "sus4": (0, 5, 7),
}
SHARP_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLAT_NAMES = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
JIANPU_DEGREES = ["1", "#1", "2", "b3", "3", "4", "#4", "5", "b6", "6", "b7", "7"]


# ----------------------------------------------------------------- helpers


def fail(message: str, code: int = 1) -> None:
    print(json.dumps({"ok": False, "error": message}))
    sys.exit(code)


def load(path: str) -> stream.Score:
    p = Path(path)
    if not p.exists():
        fail(f"File not found: {path}")
    try:
        parsed = converter.parse(str(p))
    except Exception as exc:  # music21 raises many types
        fail(f"Could not read {p.name}: {exc}")
    if isinstance(parsed, stream.Score):
        return parsed
    score = stream.Score()
    score.insert(0, parsed)
    return score


def output_path(src: str, tag: str, fmt: str = "musicxml", out: str | None = None) -> Path:
    if out:
        return Path(out)
    p = Path(src)
    stem = p.name.split(".")[0]
    return p.with_name(f"{stem}.{tag}{WRITE_FORMATS[fmt]}")


def write(score: stream.Score, dest: Path, fmt: str | None = None) -> str:
    if fmt is None:
        suffix = dest.suffix.lower()
        fmt = {".mid": "midi", ".midi": "midi", ".mxl": "mxl"}.get(suffix, "musicxml")
    dest.parent.mkdir(parents=True, exist_ok=True)
    score.write(fmt, fp=str(dest))
    return str(dest)


def is_pitched(part: stream.Stream) -> bool:
    return bool(part.pitches)


def part_label(part: stream.Stream, index: int) -> str:
    return part.partName or f"Part {index + 1}"


def pitched_parts(score: stream.Score) -> list[stream.Part]:
    return [p for p in score.parts if is_pitched(p)]


def find_part(score: stream.Score, which: str | None) -> stream.Part:
    parts = list(score.parts)
    if not parts:
        fail("The score has no parts.")
    if which is None:
        pitched = pitched_parts(score)
        return pitched[0] if pitched else parts[0]
    if which.isdigit():
        i = int(which) - 1
        if 0 <= i < len(parts):
            return parts[i]
        fail(f"There is no part {which}. The score has {len(parts)} parts.")
    for i, p in enumerate(parts):
        if which.lower() in (part_label(p, i) or "").lower():
            return p
    fail(f"No part matches '{which}'. Parts: {[part_label(p, i) for i, p in enumerate(parts)]}")
    raise AssertionError  # unreachable


def analyzed_key(score: stream.Stream) -> key.Key:
    """The written key signature wins; analysis only picks major or minor, or guesses when none is written."""
    try:
        guess = score.analyze("key")
    except Exception:
        guess = key.Key("C")
    ks = next(iter(score.recurse().getElementsByClass(key.KeySignature)), None)
    if ks is None or ks.sharps == guess.sharps:
        return guess
    return ks.asKey("minor" if guess.mode == "minor" else "major")


def parse_key_name(name: str) -> key.Key:
    """'Bb', 'F#m', 'A minor', 'Eb major' -> music21 Key."""
    m = re.match(r"^\s*([A-Ga-g])\s*([#b♯♭]?)\s*(m|min|minor|maj|major)?\s*$", name)
    if not m:
        fail(f"Could not read the key '{name}'. Use a name like C, Bb, F#m or A minor.")
    letter, accidental, mode = m.groups()
    tonic = letter.upper() + {"#": "#", "♯": "#", "b": "-", "♭": "-"}.get(accidental, "")
    minor = mode in ("m", "min", "minor")
    return key.Key(tonic.lower() if minor else tonic)


def display_name(p: pitch.Pitch) -> str:
    return p.name.replace("-", "b")


def key_name(k: key.Key) -> str:
    return f"{display_name(k.tonic)} {k.mode}"


# ----------------------------------------------------------------- commands


def cmd_info(args: argparse.Namespace) -> dict:
    s = load(args.file)
    k = analyzed_key(s)
    ts = next(iter(s.recurse().getElementsByClass(meter.TimeSignature)), None)
    mm = next(iter(s.recurse().getElementsByClass(tempo.MetronomeMark)), None)
    parts = []
    for i, p in enumerate(s.parts):
        pitches = list(p.pitches)
        info = {
            "index": i + 1,
            "name": part_label(p, i),
            "measures": len(p.getElementsByClass("Measure")),
            "notes": len(p.recurse().notes),
            "pitched": bool(pitches),
        }
        if pitches:
            low = min(pitches, key=lambda x: x.ps)
            high = max(pitches, key=lambda x: x.ps)
            info["range"] = f"{low.nameWithOctave.replace('-', 'b')} to {high.nameWithOctave.replace('-', 'b')}"
        parts.append(info)
    title = s.metadata.title if s.metadata and s.metadata.title else Path(args.file).stem
    return {
        "ok": True,
        "command": "info",
        "title": title,
        "key": key_name(k),
        "key_confidence": round(float(getattr(k, "correlationCoefficient", 0) or 0), 2),
        "time_signature": ts.ratioString if ts else None,
        "tempo_bpm": round(mm.number) if mm and mm.number else None,
        "parts": parts,
    }


def transpose_score(s: stream.Score, intv: interval.Interval) -> None:
    for p in s.parts:
        if is_pitched(p):
            p.transpose(intv, inPlace=True)


def cmd_transpose(args: argparse.Namespace) -> dict:
    s = load(args.file)
    before = analyzed_key(s)
    note_text = None
    if args.to:
        target = parse_key_name(args.to)
        if target.mode != before.mode:
            note_text = (
                f"The score is in {key_name(before)}. Transposing moves the key centre to "
                f"{display_name(target.tonic)} and keeps the {before.mode} mode."
            )
        p1 = pitch.Pitch(before.tonic.name + "4")
        p2 = pitch.Pitch(target.tonic.name + "4")
        if p2.ps - p1.ps > 6:
            p2.octave -= 1
        elif p2.ps - p1.ps < -6:
            p2.octave += 1
        intv = interval.Interval(p1, p2)
    elif args.semitones is not None:
        intv = interval.Interval(args.semitones)
        # Spell by the nearest common key so we write Bb major, not A# major.
        target_ps = (before.tonic.ps + args.semitones) % 12
        target_name = FLAT_NAMES[int(target_ps)]
        p1 = pitch.Pitch(before.tonic.name + "4")
        p2 = pitch.Pitch(target_name.replace("b", "-") + "4")
        while p2.ps - p1.ps > args.semitones:
            p2.octave -= 1
        while p2.ps - p1.ps < args.semitones:
            p2.octave += 1
        intv = interval.Interval(p1, p2)
    else:
        fail("Give --semitones N or --to KEY.")
    if args.octave:
        intv = interval.Interval(intv.semitones + 12 * args.octave)
    transpose_score(s, intv)
    after = analyzed_key(s)
    dest = write(s, output_path(args.file, "transposed", out=args.output))
    result = {
        "ok": True,
        "command": "transpose",
        "from_key": key_name(before),
        "to_key": key_name(after),
        "semitones": intv.semitones,
        "output": dest,
    }
    if note_text:
        result["note"] = note_text
    return result


def to_single_note(c: chord.Chord, keep: str) -> note.Note:
    chosen = max(c.pitches, key=lambda x: x.ps) if keep == "top" else min(c.pitches, key=lambda x: x.ps)
    n = note.Note(chosen)
    n.duration = c.duration
    if c.tie is not None:
        n.tie = c.tie
    return n


def thin_chord(c: chord.Chord, max_notes: int) -> None:
    ordered = sorted(c.pitches, key=lambda x: x.ps)
    if len(ordered) <= max_notes:
        return
    keep = [ordered[0]] + ordered[-(max_notes - 1):]
    for p in list(c.pitches):
        if p not in keep:
            c.remove(p)


def shift_into_range(n: note.NotRest, low: pitch.Pitch, high: pitch.Pitch) -> bool:
    moved = False
    for p in n.pitches:
        while p.ps < low.ps and p.ps + 12 <= high.ps:
            p.octave += 1
            moved = True
        while p.ps > high.ps and p.ps - 12 >= low.ps:
            p.octave -= 1
            moved = True
    return moved


def cmd_simplify(args: argparse.Namespace) -> dict:
    s = load(args.file)
    counts = {"grace_notes_removed": 0, "ornaments_removed": 0, "chords_thinned": 0, "notes_moved_octave": 0}
    low = high = None
    if args.range:
        m = re.match(r"^\s*([A-Ga-g][#b-]?\d)\s*-\s*([A-Ga-g][#b-]?\d)\s*$", args.range)
        if not m:
            fail("Give --range like C3-C6.")
        low = pitch.Pitch(m.group(1).replace("b", "-") if len(m.group(1)) > 2 else m.group(1))
        high = pitch.Pitch(m.group(2).replace("b", "-") if len(m.group(2)) > 2 else m.group(2))
    targets = [find_part(s, args.part)] if args.part else pitched_parts(s)
    for part in targets:
        pcs = [p.ps for p in part.pitches]
        keep = "top" if (sum(pcs) / len(pcs) if pcs else 60) >= 60 else "bottom"
        for el in list(part.recurse().notes):
            site = el.activeSite
            if el.duration.isGrace:
                site.remove(el)
                counts["grace_notes_removed"] += 1
                continue
            if el.expressions:
                counts["ornaments_removed"] += len(el.expressions)
                el.expressions = []
            if isinstance(el, chord.Chord):
                if args.level == "easy":
                    site.replace(el, to_single_note(el, keep))
                    counts["chords_thinned"] += 1
                    continue
                before = len(el.pitches)
                thin_chord(el, 3)
                if len(el.pitches) < before:
                    counts["chords_thinned"] += 1
            if low is not None and shift_into_range(el, low, high):
                counts["notes_moved_octave"] += 1
    dest = write(s, output_path(args.file, f"{args.level}", out=args.output))
    return {"ok": True, "command": "simplify", "level": args.level, **counts, "output": dest}


def best_chord(weights: list[float], bass_pc: int | None, prefer_flats: bool) -> str | None:
    if sum(weights) <= 0:
        return None
    best, best_score = None, float("-inf")
    for root in range(12):
        for quality, shape in CHORD_TEMPLATES.items():
            if len(shape) == 4 and weights[(root + shape[3]) % 12] < 0.2 * max(weights):
                continue
            members = {(root + i) % 12 for i in shape}
            inside = sum(weights[pc] for pc in members)
            outside = sum(weights[pc] for pc in range(12) if pc not in members)
            score = inside - 0.6 * outside - 0.08 * len(shape) * max(weights)
            if bass_pc == root:
                score += 0.25 * max(weights)
            if score > best_score:
                best_score = score
                names = FLAT_NAMES if prefer_flats else SHARP_NAMES
                best = names[root] + quality
    return best


def cmd_chords(args: argparse.Namespace) -> dict:
    s = load(args.file)
    k = analyzed_key(s)
    prefer_flats = k.sharps < 0 or display_name(k.tonic) in ("F", "Bb", "Eb", "Ab", "Db", "Gb")
    pitched = pitched_parts(s)
    if not pitched:
        fail("The score has no pitched parts to read chords from.")
    clean = copy.deepcopy(s)
    for g in [n for n in clean.recurse().notes if n.duration.isGrace]:
        g.activeSite.remove(g)
    reduction = clean.chordify()
    measures = list(reduction.getElementsByClass("Measure"))
    splits = 2 if args.per == "half" else 1
    chart: list[str] = []
    symbols: list[tuple[int, float, str]] = []
    for mi, m in enumerate(measures):
        length = m.barDuration.quarterLength if m.barDuration else 4.0
        for half in range(splits):
            start, end = half * length / splits, (half + 1) * length / splits
            weights = [0.0] * 12
            bass_pc, bass_ps = None, 999.0
            for c in m.recurse().getElementsByClass("Chord"):
                o = c.offset
                d = c.duration.quarterLength
                overlap = max(0.0, min(o + d, end) - max(o, start))
                if overlap <= 0:
                    continue
                for p in c.pitches:
                    weights[p.pitchClass] += overlap
                    if p.ps < bass_ps:
                        bass_ps, bass_pc = p.ps, p.pitchClass
            name = best_chord(weights, bass_pc, prefer_flats)
            label = name or "N.C."
            if not chart or chart[-1] != label or half == 0:
                chart.append(label)
            if name:
                symbols.append((mi, start, name))
    # Write the symbols over the first pitched part.
    top = pitched[0]
    top_measures = list(top.getElementsByClass("Measure"))
    last = None
    for mi, start, name in symbols:
        if mi < len(top_measures) and name != last:
            figure = re.sub(r"^([A-G])b", r"\1-", name)
            top_measures[mi].insert(start, harmony.ChordSymbol(figure))
            last = name
    dest = write(s, output_path(args.file, "chords", out=args.output))
    lines = []
    per_line = 4 * splits
    for i in range(0, len(chart), per_line):
        lines.append("| " + " | ".join(chart[i:i + per_line]) + " |")
    return {
        "ok": True,
        "command": "chords",
        "key": key_name(k),
        "bars": len(measures),
        "chart": "\n".join(lines),
        "output": dest,
        "note": "Chords are read from the written notes, one per bar (or half bar). Check them by ear.",
    }


def jianpu_token(n: note.GeneralNote, tonic_ps: float, beat: float) -> str:
    ql = n.duration.quarterLength
    if n.isRest:
        body = "0"
    else:
        p = max(n.pitches, key=lambda x: x.ps) if isinstance(n, chord.Chord) else n.pitch
        offset = p.ps - tonic_ps
        octave = int(offset // 12)
        body = JIANPU_DEGREES[int(round(offset)) % 12]
        if octave > 0:
            body += "'" * octave
        elif octave < 0:
            body += "," * (-octave)
    units = ql / beat
    if units >= 1:
        whole = int(units)
        dotted = abs(units - whole - 0.5) < 1e-6
        text = body + ("." if dotted else "") + " -" * (whole - 1)
        return text
    if abs(units - 0.75) < 1e-6:
        return body + "._"
    if units >= 0.5 - 1e-6:
        return body + "_"
    return body + "="


def cmd_jianpu(args: argparse.Namespace) -> dict:
    s = load(args.file)
    part = find_part(s, args.part)
    if not part.pitches:
        fail("That part has no pitched notes, so it cannot be written as jianpu.")
    k = analyzed_key(s)
    do_key = k if k.mode == "major" else k.relative
    tonic = pitch.Pitch(do_key.tonic.name + "4")
    pcs = [p.ps for p in part.pitches]
    avg = sum(pcs) / len(pcs)
    while avg - tonic.ps > 9:
        tonic.octave += 1
    while tonic.ps - avg > 9:
        tonic.octave -= 1
    ts = next(iter(s.recurse().getElementsByClass(meter.TimeSignature)), None)
    beat = ts.beatDuration.quarterLength if ts else 1.0
    bars = []
    for m in part.getElementsByClass("Measure"):
        tokens = [jianpu_token(n, tonic.ps, beat) for n in m.recurse().notesAndRests if not n.duration.isGrace]
        bars.append(" ".join(tokens) if tokens else "0")
    lines = []
    for i in range(0, len(bars), 4):
        lines.append("| " + " | ".join(bars[i:i + 4]) + " |")
    header = f"1={display_name(do_key.tonic)} {ts.ratioString if ts else '4/4'}"
    text = header + "\n" + "\n".join(lines)
    result = {
        "ok": True,
        "command": "jianpu",
        "part": part_label(part, list(s.parts).index(part)),
        "key": key_name(k),
        "jianpu": text,
        "legend": "' = octave up, , = octave down, _ = eighth, = = sixteenth, - = one more beat, . = dotted, 0 = rest",
    }
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
        result["output"] = args.output
    return result


def cmd_extract(args: argparse.Namespace) -> dict:
    s = load(args.file)
    part = find_part(s, args.part)
    out = stream.Score()
    if s.metadata:
        out.insert(0, s.metadata)
    out.insert(0, part)
    label = re.sub(r"[^a-z0-9]+", "-", part_label(part, list(s.parts).index(part)).lower()).strip("-") or "part"
    dest = write(out, output_path(args.file, label, out=args.output))
    return {"ok": True, "command": "extract", "part": part_label(part, list(s.parts).index(part)), "output": dest}


def cmd_convert(args: argparse.Namespace) -> dict:
    s = load(args.file)
    dest = write(s, output_path(args.file, "converted", fmt=args.to, out=args.output), fmt=args.to)
    return {"ok": True, "command": "convert", "format": args.to, "output": dest}


# ----------------------------------------------------------------- cli


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="score_tools.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser("info", help="key, time signature, tempo, parts and range")
    p.add_argument("file")
    p.set_defaults(func=cmd_info)

    p = sub.add_parser("transpose", help="change the key")
    p.add_argument("file")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--semitones", type=int, help="up (positive) or down (negative) this many semitones")
    g.add_argument("--to", help="target key, for example Bb, F#m or A minor")
    p.add_argument("--octave", type=int, default=0, help="also move this many octaves")
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_transpose)

    p = sub.add_parser("simplify", help="make a part easier to play")
    p.add_argument("file")
    p.add_argument("--level", choices=["easy", "medium"], default="medium")
    p.add_argument("--part", help="part number or name (default: every pitched part)")
    p.add_argument("--range", help="keep notes inside this range by moving octaves, for example C4-C6")
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_simplify)

    p = sub.add_parser("chords", help="name the chords and add chord symbols")
    p.add_argument("file")
    p.add_argument("--per", choices=["bar", "half"], default="bar")
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_chords)

    p = sub.add_parser("jianpu", help="numbered notation of one part")
    p.add_argument("file")
    p.add_argument("--part")
    p.add_argument("-o", "--output", help="also save the text to this file")
    p.set_defaults(func=cmd_jianpu)

    p = sub.add_parser("extract", help="keep one part")
    p.add_argument("file")
    p.add_argument("--part", required=True)
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_extract)

    p = sub.add_parser("convert", help="write as MIDI, MusicXML or MXL")
    p.add_argument("file")
    p.add_argument("--to", choices=sorted(WRITE_FORMATS), required=True)
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_convert)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(json.dumps(args.func(args), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
