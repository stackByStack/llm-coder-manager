import argparse

from ccfg_xcfg.cli_common import BRIGHT_BLUE, RESET, expand_path
from ccfg_xcfg.core import discover_codex_profiles


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="xcfg")
    parser.add_argument("--codex-dir", default="~/.codex")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    base_dir = expand_path(args.codex_dir)
    if args.command == "list":
        profiles = discover_codex_profiles(base_dir)
        for name in sorted(profiles):
            print(f"{BRIGHT_BLUE}-{RESET} {name}")
        return 0
    return 1
