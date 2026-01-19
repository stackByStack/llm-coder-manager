from ccfg_xcfg.core import mask_mapping, mask_value


def test_mask_value_prefix_and_hide():
    assert mask_value("sk-ant-123456") == "sk-ant-****"


def test_mask_value_short_string():
    assert mask_value("short") == "****"


def test_mask_mapping_by_key_name():
    data = {"API_KEY": "secret123", "ANTHROPIC_MODEL": "claude-1"}
    masked = mask_mapping(data)
    assert masked["API_KEY"] == "secr****"
    assert masked["ANTHROPIC_MODEL"] == "claude-1"
