# Third-party notices

`skills/groovesheet-arrange-for-level/references/`, `skills/groovesheet-arrange-for-level/scripts/check_level.py`, `skills/groovesheet-score-review/scripts/audit_musicxml.py`, `skills/groovesheet-score-review/scripts/probe_passage.py` and `skills/groovesheet-score-editor/references/abc.md` are adapted from [scorestarling-plugins](https://github.com/HaiyiMei/scorestarling-plugins), used under the MIT License below. Changes: renamed, reformatted, dashes replaced.

```
MIT License

Copyright (c) 2026 HaiyiMei

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Free local tools

Nothing is copied into `src/groovesheet_tools/`. The tools are written from music theory and published methods, and no third-party source code is included:

- Key estimates use the Krumhansl and Kessler key profile values, published perception data from Krumhansl, "Cognitive Foundations of Musical Pitch" (1990). The twelve numbers per mode are facts, not code.
- Tempo estimates use the general technique of spectral flux and autocorrelation described in the music information retrieval literature, written from scratch.
- Equal temperament, interval names, scales and chord spellings are standard music theory.
- The package depends on three libraries installed from PyPI, none of them copied: `mcp` (MIT), `numpy` (BSD-3-Clause) and `mido` (MIT). The tests use `pytest` (MIT).

GPL, AGPL and LGPL projects (MuseScore, Verovio, Essentia) are not used as source.
