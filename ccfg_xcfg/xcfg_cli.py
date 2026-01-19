import argparse

from ccfg_xcfg.cli_common import (
    BRIGHT_BLUE,
    BRIGHT_GREEN,
    BRIGHT_RED,
    BRIGHT_YELLOW,
    EMOJI_ACTIVE,
    EMOJI_ERROR,
    EMOJI_ITEM,
    EMOJI_WARN,
    colorize,
    expand_path,
    resolve_symlink_target,
)
from ccfg_xcfg.core import (
    create_codex_profile,
    discover_codex_profiles,
    get_codex_active_name,
    inspect_codex_profile,
    switch_codex_profile,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="xcfg")
    parser.add_argument("--codex-dir", default="~/.codex")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("current")
    use_parser = sub.add_parser("use")
    use_parser.add_argument("name")
    inspect_parser = sub.add_parser("inspect")
    inspect_parser.add_argument("name")
    create_parser = sub.add_parser("create")
    create_parser.add_argument("name")
    return parser


def _print_error(message: str) -> None:
    print(colorize(f"{EMOJI_ERROR} {message}", BRIGHT_RED))


def _print_warn(message: str) -> None:
    print(colorize(f"{EMOJI_WARN} {message}", BRIGHT_YELLOW))


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    base_dir = expand_path(args.codex_dir)
    if not base_dir.exists():
        _print_error(f"Codex dir not found: {base_dir}")
        return 1
    if args.command == "list":
        profiles = discover_codex_profiles(base_dir)
        active = get_codex_active_name(base_dir)
        auth_target = resolve_symlink_target(base_dir / "auth.json")
        cfg_target = resolve_symlink_target(base_dir / "config.toml")
        if active is None:
            auth_link = base_dir / "auth.json"
            cfg_link = base_dir / "config.toml"
            if auth_link.is_symlink() and cfg_link.is_symlink():
                _print_warn("auth.json and config.toml point to different profiles")
        for name in sorted(profiles):
            status = profiles[name]
            if name == active:
                marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
                target_text = f" -> auth:{auth_target} config:{cfg_target}"
                print(f"{marker} {name}{target_text}")
                continue
            if status["auth"] and status["config"]:
                marker = colorize(EMOJI_ITEM, BRIGHT_BLUE)
                print(f"{marker} {name}")
                continue
            missing = []
            if not status["auth"]:
                missing.append(f"auth.json.{name}")
            if not status["config"]:
                missing.append(f"config.toml.{name}")
            marker = colorize(EMOJI_WARN, BRIGHT_YELLOW)
            print(f"{marker} {name} (missing {', '.join(missing)})")
        return 0
    if args.command == "current":
        active = get_codex_active_name(base_dir)
        auth_target = resolve_symlink_target(base_dir / "auth.json")
        cfg_target = resolve_symlink_target(base_dir / "config.toml")
        if active:
            marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
            target_text = f" -> auth:{auth_target} config:{cfg_target}"
            print(f"{marker} {active}{target_text}")
            return 0
        if (base_dir / "auth.json").exists() or (base_dir / "config.toml").exists():
            _print_warn("No active Codex profile (symlinks missing or mismatched)")
            return 1
        _print_error("No active Codex profile")
        return 1
    if args.command == "use":
        try:
            switch_codex_profile(base_dir, args.name)
        except FileNotFoundError:
            _print_error(f"Missing profile pair: {args.name}")
            return 1
        marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
        auth_target = resolve_symlink_target(base_dir / "auth.json")
        cfg_target = resolve_symlink_target(base_dir / "config.toml")
        target_text = f" -> auth:{auth_target} config:{cfg_target}"
        print(f"{marker} now using {args.name}{target_text}")
        return 0
    if args.command == "inspect":
        try:
            payload = inspect_codex_profile(base_dir, args.name)
        except FileNotFoundError:
            _print_error(f"Profile not found: {args.name}")
            return 1
        header = colorize(f"{EMOJI_ITEM} {args.name}", BRIGHT_BLUE)
        print(header)
        print(colorize("auth:", BRIGHT_BLUE))
        for key in sorted(payload["auth"]):
            key_text = colorize(key, BRIGHT_BLUE)
            print(f"{key_text}={payload['auth'][key]}")
        print(colorize("config:", BRIGHT_BLUE))
        for key in sorted(payload["config"]):
            key_text = colorize(key, BRIGHT_BLUE)
            print(f"{key_text}={payload['config'][key]}")
        return 0
    if args.command == "create":
        try:
            create_codex_profile(base_dir, args.name)
        except RuntimeError as exc:
            _print_error(str(exc))
            return 1
        marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
        print(f"{marker} created auth.json.{args.name} and config.toml.{args.name}")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
