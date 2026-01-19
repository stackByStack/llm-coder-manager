from pathlib import Path

from ccfg_xcfg.core import inspect_claude_profile, inspect_codex_profile


def test_inspect_claude_profile_masks_secret(tmp_path: Path):
    data = '{"env": {"ANTHROPIC_AUTH_TOKEN": "sk-ant-123456", "ANTHROPIC_MODEL": "claude"}}'
    (tmp_path / "settings.json.alpha").write_text(data)
    result = inspect_claude_profile(tmp_path, "alpha")
    assert result["ANTHROPIC_AUTH_TOKEN"] == "sk-ant-****"
    assert result["ANTHROPIC_MODEL"] == "claude"


def test_inspect_codex_profile_masks_secret(tmp_path: Path):
    (tmp_path / "auth.json.alpha").write_text('{"api_key": "secret123"}')
    (tmp_path / "config.toml.alpha").write_text("model = 'x'")
    result = inspect_codex_profile(tmp_path, "alpha")
    assert result["auth"]["api_key"] == "secr****"
    assert result["config"]["model"] == "x"
