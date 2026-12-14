import json
from arabic_kinetic_captions import __version__
from arabic_kinetic_captions.cli import main as cli_main


def test_cli_info_json(capsys):
    rc = cli_main(["--info-json"])
    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["package"] == "arabic-kinetic-captions"
    assert payload["version"] == __version__

from arabic_kinetic_captions.effects import _shape_arabic_visual, isar
from arabic_kinetic_captions.timing import word_times


def test_arabic_shaper_and_word_timing():
    assert isar("سلام") is True
    assert isar("Hello") is False
    shaped = _shape_arabic_visual("الذكاء")
    assert isinstance(shaped, str) and len(shaped) >= 4
    timed = word_times(["هاد", "الفيديو", "احترافي"], [[0.20, 1.80]])
    assert len(timed) == 3
    assert timed[0][1] == 0.2
    assert timed[-1][2] == 1.8
