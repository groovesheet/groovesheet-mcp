"""Roman numeral analysis of a chord progression."""
from __future__ import annotations

from ..chord_symbols import parse_chord
from ..pitch import pitch_class

NUMERALS = ("I", "bII", "II", "bIII", "III", "IV", "bV", "V", "bVI", "VI", "bVII", "VII")
MAJOR_SCALE = (0, 2, 4, 5, 7, 9, 11)
MINOR_SCALE = (0, 2, 3, 5, 7, 8, 10)
MAJOR_TRIADS = ("", "m", "m", "", "", "m", "dim")
MINOR_TRIADS = ("m", "dim", "", "m", "m", "", "")
# what to append to the numeral for each chord quality
NUMERAL_TAIL = {
    "7": "7", "maj7": "maj7", "m7": "7", "mMaj7": "maj7", "7sus4": "7sus4", "9": "9", "maj9": "maj9",
    "m9": "9", "6": "6", "m6": "6", "sus2": "sus2", "sus4": "sus4", "add9": "add9", "aug": "+", "5": "5",
    "dim": "\u00b0", "dim7": "\u00b07", "m7b5": "\u00f87",
}


def triad_class(suffix: str) -> str:
    """Reduce a chord quality to "", "m" or "dim" (aug and sus count as major)."""
    if suffix in ("m", "m6", "m7", "mMaj7", "m9"):
        return "m"
    if suffix in ("dim", "dim7", "m7b5"):
        return "dim"
    return ""


def parse_key(text: str) -> tuple[str, bool]:
    """Split "C", "C major", "Am" or "A minor" into (tonic name, is_minor)."""
    parts = text.strip().split()
    if not parts:
        raise ValueError("Give a key such as C major or A minor.")
    name = parts[0]
    word = parts[1].lower() if len(parts) > 1 else ""
    if word in ("minor", "min", "m"):
        return name, True
    if word in ("major", "maj"):
        return name, False
    if not word and len(name) > 1 and name.endswith("m"):
        return name[:-1], True
    return name, False


def analyze_progression(chords: list[str], key: str) -> dict:
    """Give the Roman numeral of each chord in a progression and say if it fits the key.

    chords: chord symbols in order, for example ["C", "Am", "F", "G7"].
    key: "C" or "C major" for a major key, "Am" or "A minor" for a minor key.
    """
    tonic_name, minor = parse_key(key)
    tonic = pitch_class(tonic_name)
    scale = MINOR_SCALE if minor else MAJOR_SCALE
    triads = MINOR_TRIADS if minor else MAJOR_TRIADS
    result = []
    for symbol in chords:
        c = parse_chord(symbol)
        offset = (pitch_class(c.root) - tonic) % 12
        cls = triad_class(c.suffix)
        base = NUMERALS[offset]
        numeral = (base.lower() if cls else base) + NUMERAL_TAIL.get(c.suffix, "")
        diatonic = offset in scale and triads[scale.index(offset)] == cls
        result.append({"chord": c.symbol, "numeral": numeral, "in_key": diatonic})
    return {"key": f"{tonic_name} {'minor' if minor else 'major'}", "progression": result,
            "numerals": " ".join(r["numeral"] for r in result)}
