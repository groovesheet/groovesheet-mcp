import json

import mido
import pytest

from groovesheet_tools import cli
from groovesheet_tools.registry import BY_NAME, TOOLS
from groovesheet_tools.tools.midi_info import midi_info


def make_midi(path):
    mid = mido.MidiFile(ticks_per_beat=480)
    track = mido.MidiTrack()
    mid.tracks.append(track)
    track.append(mido.MetaMessage("track_name", name="Piano", time=0))
    track.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(100), time=0))
    track.append(mido.MetaMessage("time_signature", numerator=3, denominator=4, time=0))
    for note in (60, 64, 67):
        track.append(mido.Message("note_on", note=note, velocity=80, time=0))
        track.append(mido.Message("note_off", note=note, velocity=0, time=480))
    drums = mido.MidiTrack()
    mid.tracks.append(drums)
    drums.append(mido.Message("note_on", channel=9, note=36, velocity=100, time=0))
    mid.save(path)


def test_midi_info(tmp_path):
    path = str(tmp_path / "a.mid")
    make_midi(path)
    out = midi_info(path)
    assert out["tempos"][0]["bpm"] == 100 and out["time_signatures"] == ["3/4"]
    piano, drums = out["tracks"]
    assert piano["name"] == "Piano" and piano["lowest"] == "C4" and piano["highest"] == "G4"
    assert drums["drums"] is True and "lowest" not in drums


def test_midi_info_rejects_bad_file(tmp_path):
    bad = tmp_path / "bad.mid"
    bad.write_bytes(b"nope")
    with pytest.raises(ValueError):
        midi_info(str(bad))


def test_every_tool_is_documented_and_unique():
    names = [fn.__name__ for fn in TOOLS]
    assert len(names) == len(set(names)) == len(BY_NAME)
    for fn in TOOLS:
        assert fn.__doc__ and len(fn.__doc__.split()) > 5, fn.__name__


def test_cli_run_prints_json(capsys):
    code = cli.main(["run", "scale_notes", '{"root": "D", "scale": "dorian"}'])
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and out["ok"] and out["notes"][0] == "D"
    assert cli.main(["run", "scale_notes", '{"root": "H"}']) == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False
    assert cli.main(["run", "nope"]) == 2


def test_cli_list_names_every_tool(capsys):
    assert cli.main(["list"]) == 0
    listed = {t["tool"] for t in json.loads(capsys.readouterr().out)}
    assert listed == set(BY_NAME)


@pytest.mark.anyio
async def test_mcp_server_registers_all_tools():
    from groovesheet_tools.server import build_server

    tools = await build_server().list_tools()
    assert {t.name for t in tools} == set(BY_NAME)
    result = await build_server().call_tool("chord_notes", {"chord": "Am7"})
    assert "A" in str(result)
