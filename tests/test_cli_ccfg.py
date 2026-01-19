from pathlib import Path

from ccfg_xcfg.ccfg_cli import main as ccfg_main


def test_ccfg_list_output(tmp_path: Path, capsys):
    (tmp_path / "settings.json.alpha").write_text("{}")
    (tmp_path / "settings.json").symlink_to(tmp_path / "settings.json.alpha")
    ccfg_main(["list", "--claude-dir", str(tmp_path)])
    out = capsys.readouterr().out
    assert "alpha" in out
