from pathlib import Path

from ccfg_xcfg.core import create_claude_profile, create_codex_profile


def test_create_claude_profile_from_active(tmp_path: Path):
    source = tmp_path / "settings.json.alpha"
    source.write_text('{"env": {"X": "1"}}')
    (tmp_path / "settings.json").symlink_to(source)
    create_claude_profile(tmp_path, "beta")
    assert (tmp_path / "settings.json.beta").read_text() == source.read_text()


def test_create_codex_profile_from_active(tmp_path: Path):
    auth = tmp_path / "auth.json.alpha"
    cfg = tmp_path / "config.toml.alpha"
    auth.write_text("{}")
    cfg.write_text("model = 'x'")
    (tmp_path / "auth.json").symlink_to(auth)
    (tmp_path / "config.toml").symlink_to(cfg)
    create_codex_profile(tmp_path, "beta")
    assert (tmp_path / "auth.json.beta").exists()
    assert (tmp_path / "config.toml.beta").exists()
