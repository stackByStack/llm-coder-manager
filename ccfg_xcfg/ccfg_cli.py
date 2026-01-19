import argparse

from ccfg_xcfg.cli_common import BRIGHT_BLUE, BRIGHT_GREEN, RESET, expand_path
from ccfg_xcfg.core import discover_claude_profiles, get_claude_active_name


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ccfg")
    parser.add_argument("--claude-dir", default="~/.claude")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("current")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    base_dir = expand_path(args.claude_dir)
    if args.command == "list":
        active = get_claude_active_name(base_dir)
        for name in discover_claude_profiles(base_dir):
            marker = f"{BRIGHT_GREEN}*{RESET}" if name == active else f"{BRIGHT_BLUE}-{RESET}"
            print(f"{marker} {name}")
        return 0
    if args.command == "current":
        print(get_claude_active_name(base_dir) or "")
        return 0
    return 1
