from pathlib import Path

from ccfg_xcfg.core import discover_claude_profiles, get_claude_active_name


def test_discover_claude_profiles(tmp_path: Path):
    (tmp_path / "settings.json.alpha").write_text("{}")
    (tmp_path / "settings.json.beta").write_text("{}")
    profiles = discover_claude_profiles(tmp_path)
    assert profiles == ["alpha", "beta"]


def test_get_claude_active_name(tmp_path: Path):
    target = tmp_path / "settings.json.alpha"
    target.write_text("{}")
    link = tmp_path / "settings.json"
    link.symlink_to(target)
    assert get_claude_active_name(tmp_path) == "alpha"
