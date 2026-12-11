---
name: groovesheet-arrange-for-level
description: Check what grade a score is and make it playable at a student's level. Use when someone asks "what grade is this?", "is this OK for a Grade 2 pianist?", "make it suitable for a beginner violinist", or wants a student edition of a song for piano, guitar, ukulele, violin, viola, cello, double bass, flute, clarinet, oboe, bassoon, saxophone, trumpet, horn, trombone, recorder, voice, drums, erhu, dizi or guzheng.
---

# Arrange for a level

For a song or transcription that is on GrooveSheet, the hosted `check_grade` tool gives the same grade check from the song id, and `edit_score` makes the easier version ("make it easier for a beginner"), with no download. Use the scripts below for a score file the person attached, or for instruments the hosted tools do not cover.

Two scripts work together:

- `scripts/check_level.py` measures a MusicXML score against an instrument's grade profile (key, meter, rhythm, range, chord size, stretches, leaps, tempo, length) and says what is over the level, bar by bar. Standard library only.
- `../groovesheet-score-editor/scripts/score_tools.py` makes the changes (transpose to an easier key, simplify, keep notes in range).

## Steps

1. Get the score as MusicXML (download it from the GrooveSheet song page, or `score_tools.py convert song.mid --to musicxml`).
2. Find the level it is now: `python scripts/check_level.py song.musicxml --instrument piano --estimate`.
3. Pick the target. Plain words map to grades in [references/levels.md](references/levels.md) ("beginner" is Initial or Grade 1, "one year of lessons" about Grade 1 to 2). Other systems (Trinity, RCM, AMEB, Chinese boards) are mapped there too. When unsure, aim one step easier and say so.
4. Check against the target: `python scripts/check_level.py song.musicxml --instrument piano --grade 2 --mark marked.musicxml`. The marked copy colours every note that broke a check red, for a before and after.
5. Fix what is over, easiest first:
   - key with too many sharps or flats: `score_tools.py transpose --to <easier key>`;
   - chords too big or ornaments: `score_tools.py simplify --level medium`, or `--level easy` for one note at a time;
   - notes out of range: `score_tools.py simplify --range <low>-<high>` with the range from the instrument file in `references/instruments/`.
6. Run step 4 again on the new file until nothing is over. Report the grade before and after, what changed, and the new file path.

## Instruments

`python scripts/check_level.py --list` lists every profile. Each instrument has a plain guide in `references/instruments/<name>.md` (range, keys, techniques by grade). Instruments without a profile are covered in `references/other-instruments.md`.

## Say plainly

- The check measures notation, not musicianship. A clean result does not prove the tune survived or that it sounds good: play it and listen.
- Grade equivalences between boards are working conventions, not official tables (see `references/levels.md`).

The level references and `check_level.py` are adapted from an MIT-licensed project; see `THIRD_PARTY_NOTICES.md`.
