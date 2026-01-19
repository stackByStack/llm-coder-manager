from pathlib import Path

from ccfg_xcfg.core import replace_with_symlink


def test_replace_with_symlink_backs_up_regular_file(tmp_path: Path):
    target = tmp_path / "settings.json.alpha"
    target.write_text("{}")
    active = tmp_path / "settings.json"
    active.write_text("old")
    replace_with_symlink(active, target)
    assert active.is_symlink()
    assert Path(active.readlink()) == target
    assert (tmp_path / "settings.json.bak").exists()


def test_replace_with_symlink_increments_backup(tmp_path: Path):
    target = tmp_path / "settings.json.alpha"
    target.write_text("{}")
    active = tmp_path / "settings.json"
    (tmp_path / "settings.json.bak").write_text("old")
    active.write_text("old2")
    replace_with_symlink(active, target)
    assert (tmp_path / "settings.json.bak.1").exists()
