from pathlib import Path

from ccfg_xcfg.ccfg_cli import main as ccfg_main
from ccfg_xcfg.xcfg_cli import main as xcfg_main


def test_ccfg_use_switches_symlink(tmp_path: Path):
    (tmp_path / "settings.json.alpha").write_text("{}")
    ccfg_main(["use", "alpha", "--claude-dir", str(tmp_path)])
    assert (tmp_path / "settings.json").is_symlink()


def test_xcfg_use_requires_pair(tmp_path: Path, capsys):
    (tmp_path / "auth.json.alpha").write_text("{}")
    xcfg_main(["use", "alpha", "--codex-dir", str(tmp_path)])
    assert "missing" in capsys.readouterr().out.lower()
