from pathlib import Path

from ccfg_xcfg.xcfg_cli import main as xcfg_main


def test_xcfg_list_output(tmp_path: Path, capsys):
    (tmp_path / "auth.json.alpha").write_text("{}")
    (tmp_path / "config.toml.alpha").write_text("model = 'x'")
    xcfg_main(["list", "--codex-dir", str(tmp_path)])
    out = capsys.readouterr().out
    assert "alpha" in out
