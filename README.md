# GrooveSheet

<img src="assets/logo.png" width="72" alt="GrooveSheet logo" align="right">

GrooveSheet is an AI sheet music assistant for ChatGPT, Claude, Claude Code, Codex, Gemini CLI, Cursor, VS Code and Cline. Ask for anything to do with the notes in a song: find the sheet music, transcribe a recording or a YouTube link into drum, piano, guitar TAB or bass notation, get the chords, split the song into stems, turn audio into MIDI, then transpose it, make it easier, add chord symbols or write it as jianpu.

It works on a real library: hundreds of popular songs are already transcribed on [groovesheet.net](https://www.groovesheet.net), so many requests are answered in seconds, for free, before anything needs uploading.

![A GrooveSheet score with every separated part](assets/screenshot-score.png)

## Install

| App | How |
| --- | --- |
| ChatGPT | Settings > Apps > Advanced > Developer mode, create an app with `https://api.groovesheet.net/mcp`, sign in. [Steps](docs/chatgpt.md) |
| Claude | Settings > Connectors > Add custom connector, paste `https://api.groovesheet.net/mcp`, connect your account. [Steps](docs/claude.md) |
| Claude Code | The two commands below |
| Codex | `codex mcp add groovesheet --url https://api.groovesheet.net/mcp`. [Steps](docs/codex.md) |
| Gemini CLI | `gemini extensions install https://github.com/groovesheet/groovesheet-plugins` |
| Cursor | [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=groovesheet&config=eyJ1cmwiOiJodHRwczovL2FwaS5ncm9vdmVzaGVldC5uZXQvbWNwIn0=), or use `.mcp.json` from this repo. [Steps](docs/cursor.md) |
| VS Code | `.vscode/mcp.json`: `{"servers":{"groovesheet":{"type":"http","url":"https://api.groovesheet.net/mcp"}}}` |
| Cline and other MCP apps | Remote server URL `https://api.groovesheet.net/mcp`. [Steps](docs/other-clients.md) |

Claude Code:

```
/plugin marketplace add groovesheet/groovesheet-plugins
/plugin install groovesheet@groovesheet
```

You sign in with a free GrooveSheet account the first time. No API key and no local server. Only want to search the song library, without signing in? Use `https://api.groovesheet.net/mcp/public`.

## Try it

- "Find drum sheet music for Dynamite by BTS."
- "Which parts of Easy On Me by Adele have sheet music?"
- "Turn this YouTube video into guitar TAB."
- "Transcribe my voice memo's piano part and give me the MIDI."
- "What are the chords of this song?"
- "Split this song into vocals, drums, bass and the rest."
- "Put this score in Bb for my singer and make it easier for a beginner."
- "Write the melody out in jianpu."

## What it does

| Job | How GrooveSheet does it |
| --- | --- |
| Find sheet music for a song | Searches the library, says which parts (drums, piano, guitar, bass) have a readable score, and links the song page, PDF and Guitar Pro file |
| Audio or video to sheet music | MP3, WAV, voice memo, or a YouTube, Spotify, TikTok or bilibili link, written out as drum, piano, guitar (with TAB) or bass notation |
| Chord chart | The chords of the whole song, read from the full mix |
| Stems | Vocals, drums, bass, piano, guitar and the rest as separate audio |
| Audio to MIDI and MusicXML | MIDI for any DAW, MusicXML for MuseScore, Sibelius, Dorico and Finale, Guitar Pro for Guitar Pro and TuxGuitar |
| Transpose | Any key, by name or by semitones |
| Make it easier | One note at a time for beginners, fewer notes per chord, notes kept inside a range |
| Add chords | Chord symbols written over the score, plus a text chord chart |
| Grade check | Measures a score against ABRSM-style grade profiles for 23 instruments and marks every bar that is too hard |
| Student edition | Transposes, simplifies and keeps notes in range until the score passes the target grade |
| Jianpu | The melody as numbered notation |
| Practice | The song page plays every separated part at 0.5x to 2x with a moving playhead; the practice skill builds a plan for the hard bars |

Transposing, simplifying, grade checks, chords, jianpu and format conversion run in the chat through [`score_tools.py`](skills/groovesheet-score-editor/scripts/score_tools.py), in any app that can run code (Claude Code, Codex, Gemini CLI, Cursor, Cline, Claude with code execution).

## Tools

| Tool | Sign-in | What it does |
| --- | --- | --- |
| `search_songs` | no | Search the library by song or artist, filter by instrument or format |
| `get_song` | no | Every part of one song and its notation level: sheet music, MIDI only or audio only |
| `get_download_links` | no | Song page, PDF and Guitar Pro links for one part |
| `create_upload_link` | yes | A one-time link to upload a song or paste a video link (drums, piano, guitar, bass, chords, stems or MIDI) |
| `get_upload_status` | yes | Where an upload stands, with a link to the result |
| `list_my_jobs` | yes | Your recent transcriptions |
| `get_job` | yes | One transcription and its result links |
| `get_account` | yes | Your plan and minutes left |

Every tool is read-only except `create_upload_link`, which creates the link and nothing else.

## Skills

| Skill | For |
| --- | --- |
| [groovesheet-find-sheet-music](skills/groovesheet-find-sheet-music/SKILL.md) | Sheet music, TAB, chords, MIDI or stems for a named song |
| [groovesheet-transcribe](skills/groovesheet-transcribe/SKILL.md) | Turning a recording or a video link into notation |
| [groovesheet-stems-and-midi](skills/groovesheet-stems-and-midi/SKILL.md) | Vocal removal, backing tracks, audio to MIDI, MusicXML |
| [groovesheet-score-editor](skills/groovesheet-score-editor/SKILL.md) | Transpose, simplify, chords, jianpu, extract a part, convert |
| [groovesheet-arrange-for-level](skills/groovesheet-arrange-for-level/SKILL.md) | Grade check and student editions for piano, guitar, strings, winds, brass, voice, drums and Chinese instruments |
| [groovesheet-practice](skills/groovesheet-practice/SKILL.md) | Learning a part, slowing it down, plans for students |

Install the skills on their own with `npx skills add groovesheet/groovesheet-plugins`.

## Pricing

Searching the library, reading scores and playing the separated parts in the browser are free. Downloads (PDF, Guitar Pro, MusicXML, MIDI, stems) need a free account. Transcribing your own song starts with a free preview; the full song uses minutes from your plan, and only you can start it, on groovesheet.net. The assistant never spends minutes or buys anything. Nothing is sold inside ChatGPT or Claude. [Plans](https://www.groovesheet.net/pricing)

AI transcription can contain wrong notes or rhythms. Listen to the result and check it before you rely on it.

## Privacy

The signed-in server can read your GrooveSheet plan and jobs and create upload links. Audio you upload is processed and stored by GrooveSheet. [Privacy policy](https://www.groovesheet.net/privacy-policy)

## Links

- Website: https://www.groovesheet.net
- MCP and API docs: https://www.groovesheet.net/developers/docs
- SDK and CLI: [groovesheet-sdk](https://github.com/groovesheet/groovesheet-sdk) (`npm i @groovesheet/sdk`)
- Official MCP Registry: `net.groovesheet/mcp`
- For agents: [AGENTS.md](AGENTS.md), [llms-install.md](llms-install.md), https://www.groovesheet.net/llms.txt
- Support: support@groovesheet.net

The plugin files are MIT licensed; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for adapted files. The license does not cover the hosted GrooveSheet service, its models or customer audio and scores.
