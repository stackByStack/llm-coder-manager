from pathlib import Path
import json
import shutil


SECRET_KEYWORDS = ("TOKEN", "KEY", "SECRET", "PASSWORD")


def mask_value(value: str) -> str:
    if not value or len(value) <= 6:
        return "****"
    if value.startswith("sk-"):
        second_dash = value.find("-", value.find("-") + 1)
        if second_dash != -1:
            return f"{value[: second_dash + 1]}****"
    return f"{value[:4]}****"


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


def discover_codex_profiles(base_dir: Path) -> dict[str, dict[str, bool]]:
    profiles: dict[str, dict[str, bool]] = {}
    for path in base_dir.glob("auth.json.*"):
        name = path.name.split("auth.json.", 1)[1]
        profiles.setdefault(name, {"auth": False, "config": False})
        profiles[name]["auth"] = True
    for path in base_dir.glob("config.toml.*"):
        name = path.name.split("config.toml.", 1)[1]
        profiles.setdefault(name, {"auth": False, "config": False})
        profiles[name]["config"] = True
    return profiles


def get_codex_active_name(base_dir: Path) -> str | None:
    auth_link = base_dir / "auth.json"
    cfg_link = base_dir / "config.toml"
    if not (auth_link.is_symlink() and cfg_link.is_symlink()):
        return None
    auth_target = Path(auth_link.readlink()).name
    cfg_target = Path(cfg_link.readlink()).name
    if "auth.json." not in auth_target or "config.toml." not in cfg_target:
        return None
    auth_name = auth_target.split("auth.json.", 1)[1]
    cfg_name = cfg_target.split("config.toml.", 1)[1]
    return auth_name if auth_name == cfg_name else None


def next_backup_path(path: Path) -> Path:
    backup = path.with_suffix(path.suffix + ".bak")
    if not backup.exists():
        return backup
    index = 1
    while True:
        candidate = Path(f"{backup}.{index}")
        if not candidate.exists():
            return candidate
        index += 1


def replace_with_symlink(active_path: Path, target: Path) -> None:
    if active_path.exists() and not active_path.is_symlink():
        backup = next_backup_path(active_path)
        active_path.rename(backup)
    if active_path.exists() or active_path.is_symlink():
        active_path.unlink()
    active_path.symlink_to(target)


def resolve_link_target(link: Path) -> Path:
    target = link.readlink()
    if target.is_absolute():
        return target
    return (link.parent / target).resolve()


def switch_claude_profile(base_dir: Path, name: str) -> None:
    target = base_dir / f"settings.json.{name}"
    if not target.exists():
        raise FileNotFoundError(str(target))
    replace_with_symlink(base_dir / "settings.json", target)


def switch_codex_profile(base_dir: Path, name: str) -> None:
    auth = base_dir / f"auth.json.{name}"
    cfg = base_dir / f"config.toml.{name}"
    if not auth.exists() or not cfg.exists():
        raise FileNotFoundError("missing pair")
    replace_with_symlink(base_dir / "auth.json", auth)
    replace_with_symlink(base_dir / "config.toml", cfg)


def create_claude_profile(base_dir: Path, name: str) -> None:
    link = base_dir / "settings.json"
    if not link.is_symlink():
        raise RuntimeError("No active Claude profile")
    source = resolve_link_target(link)
    dest = base_dir / f"settings.json.{name}"
    shutil.copy2(source, dest)


def create_codex_profile(base_dir: Path, name: str) -> None:
    auth_link = base_dir / "auth.json"
    cfg_link = base_dir / "config.toml"
    if not (auth_link.is_symlink() and cfg_link.is_symlink()):
        raise RuntimeError("No active Codex profile")
    auth_src = resolve_link_target(auth_link)
    cfg_src = resolve_link_target(cfg_link)
    shutil.copy2(auth_src, base_dir / f"auth.json.{name}")
    shutil.copy2(cfg_src, base_dir / f"config.toml.{name}")


def inspect_claude_profile(base_dir: Path, name: str) -> dict:
    path = base_dir / f"settings.json.{name}"
    payload = json.loads(path.read_text())
    env = payload.get("env", {})
    if not isinstance(env, dict):
        return {}
    return mask_mapping(env)


def inspect_codex_profile(base_dir: Path, name: str) -> dict:
    auth_path = base_dir / f"auth.json.{name}"
    cfg_path = base_dir / f"config.toml.{name}"
    auth = json.loads(auth_path.read_text())
    try:
        import tomllib  # py3.11+
        config = tomllib.loads(cfg_path.read_text())
    except ModuleNotFoundError:
        import tomli
        config = tomli.loads(cfg_path.read_text())
    return {
        "auth": mask_mapping(auth),
        "config": mask_mapping(config),
    }
