# GrooveSheet

<img src="assets/logo.png" width="72" alt="GrooveSheet logo" align="right">

GrooveSheet is an AI sheet music assistant for ChatGPT, Claude, Claude Code, Codex, Gemini CLI, Cursor, VS Code and Cline. Ask for anything to do with the notes in a song: find the sheet music, transcribe a recording or a YouTube link into drum, piano, guitar TAB or bass notation, get the chords, split the song into stems, turn audio into MIDI, then transpose it, make it easier, add chord symbols or write it as jianpu. This repo also holds 17 free music tools that run on your own machine with no account: tuner, scales, chords, guitar shapes, tempo, key and BPM estimates, click tracks and more.

[![Install in Cursor](https://img.shields.io/badge/Cursor-Install_server-000000?style=for-the-badge&logo=cursor&logoColor=white)](https://cursor.com/install-mcp?name=groovesheet&config=eyJ1cmwiOiJodHRwczovL2FwaS5ncm9vdmVzaGVldC5uZXQvbWNwIn0=)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_server-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=groovesheet&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A//api.groovesheet.net/mcp%22%7D)
[![Add to Claude](https://img.shields.io/badge/Claude-Add_connector-D97757?style=for-the-badge&logo=anthropic&logoColor=white)](docs/claude.md)
[![Use in ChatGPT](https://img.shields.io/badge/ChatGPT-Setup_steps-10A37F?style=for-the-badge&logo=openai&logoColor=white)](docs/chatgpt.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/groovesheet/groovesheet-plugins)](https://github.com/groovesheet/groovesheet-plugins/releases)
[![CI](https://github.com/groovesheet/groovesheet-plugins/actions/workflows/ci.yml/badge.svg)](https://github.com/groovesheet/groovesheet-plugins/actions/workflows/ci.yml)
[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-net.groovesheet%2Fmcp-informational)](https://registry.modelcontextprotocol.io/v0/servers?search=net.groovesheet/mcp)

![GrooveSheet finding drum sheet music inside Claude](assets/demo.gif)

It works on a real library: hundreds of popular songs are already transcribed on [groovesheet.net](https://www.groovesheet.net), so many requests are answered in seconds, for free, before anything needs uploading.

![A GrooveSheet score with every separated part](assets/screenshot-score.png)

## Install

| App | How |
| --- | --- |
| ChatGPT | Settings > Apps > Advanced > Developer mode, create an app with `https://api.groovesheet.net/mcp`, sign in. [Steps](docs/chatgpt.md) |
| Claude | Settings > Connectors > Add custom connector, paste `https://api.groovesheet.net/mcp`, connect your account. [Steps](docs/claude.md) |
| Claude Code | The two commands below |
| Codex | `codex mcp add groovesheet --url https://api.groovesheet.net/mcp`. [Steps](docs/codex.md) |
| Gemini CLI | The command below |
| Cursor | The button above, or `.mcp.json` from this repo. [Steps](docs/cursor.md) |
| VS Code | The button above, or `.vscode/mcp.json`: `{"servers":{"groovesheet":{"type":"http","url":"https://api.groovesheet.net/mcp"}}}` |
| Cline and other MCP apps | Remote server URL `https://api.groovesheet.net/mcp`. [Steps](docs/other-clients.md) |

Claude Code:

```
/plugin marketplace add groovesheet/groovesheet-plugins#release
/plugin install groovesheet@groovesheet
```

Gemini CLI:

```
gemini extensions install https://github.com/groovesheet/groovesheet-plugins --ref release
```

You sign in with a free GrooveSheet account the first time. No API key. Only want to search the song library, without signing in? Use `https://api.groovesheet.net/mcp/public`. The free tools below need neither.

## Try it

- "Find drum sheet music for Dynamite by BTS."
- "Turn this YouTube video into guitar TAB."
- "Put this score in Bb for my singer and make it easier for a beginner."
- "What key and tempo is this recording? Then show me how to play its chords on guitar."
- "Write the melody out in jianpu."

## Free tools (run locally, no account)

Seventeen tools run on your own computer. They never call GrooveSheet or any other server, and they need no account. Use them as a local MCP server, as a skill with a script, or as plain Python functions.

| Tool | What it does |
| --- | --- |
| `tune_frequency` | Nearest note for a frequency in Hz, with cents sharp or flat |
| `note_frequency` | Frequency and MIDI number of a note such as A4 |
| `instrument_tuning` | Open strings and frequencies for guitar (and alternate tunings), bass, ukulele, violin, viola, cello, mandolin |
| `detect_pitch` | Pitch of one sustained note in a WAV file, like a tuner (estimate) |
| `scale_notes` | Notes of 12 scales and modes, spelled with the right letters |
| `chord_notes` | Notes in a chord symbol such as Bbmaj7 or G/B |
| `interval_between` | Name the interval between two notes |
| `find_chord` | Name the chord a set of notes makes, with inversions |
| `analyze_progression` | Roman numerals for a chord progression, and whether each chord fits the key |
| `transpose_chords` | Transpose a text chord chart (chords above lyrics, or inline [C]) and keep the layout |
| `chord_shapes` | Guitar and ukulele fingerings for a chord, drawn as ASCII tab |
| `bpm_to_ms` | Milliseconds and Hz for every note value at a tempo, plus dotted and triplet |
| `tap_tempo` | Tempo from tap times |
| `detect_bpm` | Estimate the tempo of a WAV file (estimate, lists half and double) |
| `detect_key` | Estimate the key of a WAV file (estimate, lists runners-up) |
| `make_click_track` | Write a metronome click track as a WAV file |
| `midi_info` | Tempo, time signature, length and note range of each track in a MIDI file |

Score files (MusicXML, MIDI) are handled by the [score editor skill](skills/groovesheet-score-editor/SKILL.md): transpose, simplify, chords, jianpu, extract a part, convert, and the [grade check](skills/groovesheet-arrange-for-level/SKILL.md).

Add the local server to your client:

```
claude mcp add groovesheet-tools -- uvx --from git+https://github.com/groovesheet/groovesheet-plugins@release groovesheet-tools
```

```json
{
  "mcpServers": {
    "groovesheet-tools": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/groovesheet/groovesheet-plugins@release", "groovesheet-tools"]
    }
  }
}
```

That JSON also works in `.cursor/mcp.json` and Claude Desktop. It needs [uv](https://docs.astral.sh/uv/). No uv? Use the skill: `python skills/groovesheet-free-tools/scripts/run_tool.py list`. The detectors read WAV files and give estimates, so check them by ear. How each tool is built, tested and rebuilt is in [AGENTS.md](AGENTS.md).

## Hosted tools

| Tool | Sign-in | What it does |
| --- | --- | --- |
| `search_songs` | no | Search the library by song or artist, filter by instrument or format |
| `get_song` | no | Every part of one song and its notation level: sheet music, MIDI only or audio only |
| `get_download_links` | no | Song page, PDF and Guitar Pro links for one part |
| `create_upload_link` | yes | A one-time link to upload a song or paste a video link (drums, piano, guitar, bass, chords, stems, MIDI, a melody), a PDF or photo of printed sheet music, or a MIDI, MusicXML or ABC file |
| `get_upload_status` | yes | Where an upload stands, with a link to the result |
| `list_my_jobs` | yes | Your recent transcriptions |
| `get_job` | yes | One transcription and its result links |
| `get_account` | yes | Your plan and minutes left |
| `edit_score` | no | Change a score in plain words: transpose, simplify (beginner, intermediate, keep a range), chord symbols, piano fingerings, jianpu, guitar TAB, arrange for another instrument, extract a part. Every edit is a new version with undo, returned as a groovesheet.net link |
| `check_grade` | no | Syllabus grade of a score, with the exact things that keep it from the grade below |
| `get_jianpu` | no | A score in jianpu (numbered notation) |
| `create_practice_link` | no | A shareable practice page, no sign-in: speed control, loop a passage, separate hands, on-screen keyboard with fingers |

The four score editor tools take a song (`track_id`), a transcription (`job_id`) or an earlier edit (`edit_id`). Every hosted tool is read-only except `create_upload_link`, which creates the link, and `edit_score` and `create_practice_link`, which store the edited score as a new version and nothing else.

## Skills

| Skill | For |
| --- | --- |
| [groovesheet-find-sheet-music](skills/groovesheet-find-sheet-music/SKILL.md) | Sheet music, TAB, chords, MIDI or stems for a named song |
| [groovesheet-transcribe](skills/groovesheet-transcribe/SKILL.md) | Turning a recording or a video link into notation |
| [groovesheet-stems-and-midi](skills/groovesheet-stems-and-midi/SKILL.md) | Vocal removal, backing tracks, audio to MIDI, MusicXML |
| [groovesheet-score-editor](skills/groovesheet-score-editor/SKILL.md) | Transpose, simplify, chords, fingerings, jianpu, TAB, extract a part, convert (hosted tools or local script) |
| [groovesheet-arrange-for-level](skills/groovesheet-arrange-for-level/SKILL.md) | Grade check and student editions for piano, guitar, strings, winds, brass, voice, drums and Chinese instruments |
| [groovesheet-practice](skills/groovesheet-practice/SKILL.md) | Learning a part, slowing it down, plans for students |
| [groovesheet-free-tools](skills/groovesheet-free-tools/SKILL.md) | The 17 free local tools above |

Install the skills on their own with `npx skills add groovesheet/groovesheet-plugins`.

## Pricing

Searching the library, reading scores, the free local tools and playing the separated parts in the browser are free. Downloads (PDF, Guitar Pro, MusicXML, MIDI, stems) need a free account. Transcribing your own song starts with a free preview; the full song uses minutes from your plan, and only you can start it, on groovesheet.net. The assistant never spends minutes or buys anything. Nothing is sold inside ChatGPT or Claude. [Plans](https://www.groovesheet.net/pricing)

AI transcription can contain wrong notes or rhythms. Listen to the result and check it before you rely on it.

## Privacy

The free local tools and the score editor run on your machine: nothing leaves it. The hosted server searches the song library; the signed-in server can also read your GrooveSheet plan and jobs and create upload links. Audio you upload is processed and stored by GrooveSheet. [Privacy policy](https://www.groovesheet.net/privacy-policy)

## Versions and development

`main` is where work happens. `release` always points at the latest tagged release, and the install commands above use it, so a half-finished change never reaches an install. Releases are tagged `vX.Y.Z` on [GitHub Releases](https://github.com/groovesheet/groovesheet-plugins/releases).

Run the tests with `bash scripts/ci.sh`: it makes a throwaway virtual environment, installs the package with its test dependencies and runs every test. CI does the same on each push.

## Links

- Website: https://www.groovesheet.net
- MCP and API docs: https://www.groovesheet.net/developers/docs
- Hosted MCP server only: [groovesheet-mcp](https://github.com/groovesheet/groovesheet-mcp)
- SDK and CLI: [groovesheet-sdk](https://github.com/groovesheet/groovesheet-sdk) (`npm i @groovesheet/sdk`)
- Official MCP Registry: `net.groovesheet/mcp`
- For agents: [AGENTS.md](AGENTS.md), [llms-install.md](llms-install.md), https://www.groovesheet.net/llms.txt
- Notices: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
- Support: support@groovesheet.net

The plugin files and the free local tools are MIT licensed. The licence does not cover the hosted GrooveSheet service, its models or customer audio and scores.
