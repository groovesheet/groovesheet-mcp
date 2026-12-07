---
name: groovesheet-practice
description: Help someone practise a song from GrooveSheet. Use when they want to learn a part, slow a passage down, loop a hard bar, play along without the original part, or plan practice for a lesson or a student.
---

# Practise a song

1. Find or transcribe the part (skills `groovesheet-find-sheet-music`, `groovesheet-transcribe`).
2. For a piano or other pitched part, call `create_practice_link` and send the link: speed control, loop a passage, separate hands, an on-screen keyboard showing the keys and fingers, and no sign-in. Also send the song page link. On it they can read the score with a moving playhead, play each separated part on its own, and slow it down or speed it up (0.5x to 2x).
3. Build a short plan from the score:
   - Use `score_tools.py info` (skill `groovesheet-score-editor`) for key, tempo and range when they have the file.
   - Pick the two or three hardest bars. Practise them alone at 60 percent of the tempo, then 75, 90 and full speed, four clean repeats each.
   - Then play the section around them, then the whole song along with the recording.
4. If it is too hard, offer an easier version with `edit_score` ("make it easier for a beginner") or `score_tools.py simplify --level easy`, or a friendlier key with "transpose to ...". `check_grade` says which grade the part sits at.
5. Free tools that help: https://www.groovesheet.net/tools/metronome, https://www.groovesheet.net/tools/song-speed-changer, https://www.groovesheet.net/tools/tuner.

For a teacher with several students, write one plan per student level and send each the same song page link.
