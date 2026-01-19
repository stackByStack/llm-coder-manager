from pathlib import Path

from ccfg_xcfg.core import discover_codex_profiles, get_codex_active_name


def test_discover_codex_profiles(tmp_path: Path):
    (tmp_path / "auth.json.alpha").write_text("{}")
    (tmp_path / "config.toml.alpha").write_text("model = 'x'")
    (tmp_path / "auth.json.beta").write_text("{}")
    profiles = discover_codex_profiles(tmp_path)
    assert profiles["alpha"] == {"auth": True, "config": True}
    assert profiles["beta"] == {"auth": True, "config": False}


def test_get_codex_active_name(tmp_path: Path):
    auth = tmp_path / "auth.json.alpha"
    cfg = tmp_path / "config.toml.alpha"
    auth.write_text("{}")
    cfg.write_text("model = 'x'")
    (tmp_path / "auth.json").symlink_to(auth)
    (tmp_path / "config.toml").symlink_to(cfg)
    assert get_codex_active_name(tmp_path) == "alpha"
