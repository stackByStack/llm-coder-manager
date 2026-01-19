from pathlib import Path


SECRET_KEYWORDS = ("TOKEN", "KEY", "SECRET", "PASSWORD")


def mask_value(value: str) -> str:
    if not value or len(value) <= 6:
        return "****"
    return f"{value[:6]}****"


def mask_mapping(data: dict) -> dict:
    masked = {}
    for key, value in data.items():
        if isinstance(value, str) and any(k in key.upper() for k in SECRET_KEYWORDS):
            masked[key] = mask_value(value)
        else:
            masked[key] = value
    return masked


def discover_claude_profiles(base_dir: Path) -> list[str]:
    names = []
    for path in sorted(base_dir.glob("settings.json.*")):
        suffix = path.name.split("settings.json.", 1)[1]
        names.append(suffix)
    return names


def get_claude_active_name(base_dir: Path) -> str | None:
    link = base_dir / "settings.json"
    if not link.is_symlink():
        return None
    target = Path(link.readlink()).name
    if "settings.json." not in target:
        return None
    return target.split("settings.json.", 1)[1]
