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
    create_claude_profile,
    discover_claude_profiles,
    get_claude_active_name,
    inspect_claude_profile,
    switch_claude_profile,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ccfg")
    parser.add_argument("--claude-dir", default="~/.claude")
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
    base_dir = expand_path(args.claude_dir)
    if not base_dir.exists():
        _print_error(f"Claude dir not found: {base_dir}")
        return 1
    if args.command == "list":
        active = get_claude_active_name(base_dir)
        active_target = resolve_symlink_target(base_dir / "settings.json")
        if active is None and (base_dir / "settings.json").exists():
            if not (base_dir / "settings.json").is_symlink():
                _print_warn("settings.json is not a symlink; it will be backed up on use")
        for name in discover_claude_profiles(base_dir):
            if name == active:
                target_text = f" -> {active_target}" if active_target else ""
                marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
                print(f"{marker} {name}{target_text}")
            else:
                marker = colorize(EMOJI_ITEM, BRIGHT_BLUE)
                print(f"{marker} {name}")
        return 0
    if args.command == "current":
        active = get_claude_active_name(base_dir)
        target = resolve_symlink_target(base_dir / "settings.json")
        if active:
            marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
            target_text = f" -> {target}" if target else ""
            print(f"{marker} {active}{target_text}")
            return 0
        if (base_dir / "settings.json").exists():
            _print_warn("settings.json is not a symlink; no active profile detected")
            return 1
        _print_error("No active Claude profile")
        return 1
    if args.command == "use":
        try:
            switch_claude_profile(base_dir, args.name)
        except FileNotFoundError:
            _print_error(f"Profile not found: {args.name}")
            return 1
        marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
        target = resolve_symlink_target(base_dir / "settings.json")
        target_text = f" -> {target}" if target else ""
        print(f"{marker} now using {args.name}{target_text}")
        return 0
    if args.command == "inspect":
        try:
            env = inspect_claude_profile(base_dir, args.name)
        except FileNotFoundError:
            _print_error(f"Profile not found: {args.name}")
            return 1
        header = colorize(f"{EMOJI_ITEM} {args.name}", BRIGHT_BLUE)
        print(header)
        for key in sorted(env):
            key_text = colorize(key, BRIGHT_BLUE)
            print(f"{key_text}={env[key]}")
        return 0
    if args.command == "create":
        try:
            create_claude_profile(base_dir, args.name)
        except RuntimeError as exc:
            _print_error(str(exc))
            return 1
        marker = colorize(EMOJI_ACTIVE, BRIGHT_GREEN)
        print(f"{marker} created settings.json.{args.name}")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
