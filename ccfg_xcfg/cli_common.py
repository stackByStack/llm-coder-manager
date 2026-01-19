from pathlib import Path

BRIGHT_GREEN = "\033[1;92m"
BRIGHT_BLUE = "\033[1;94m"
BRIGHT_YELLOW = "\033[1;93m"
BRIGHT_RED = "\033[1;91m"
RESET = "\033[0m"

EMOJI_ACTIVE = "✅"
EMOJI_ITEM = "📄"
EMOJI_WARN = "⚠️"
EMOJI_ERROR = "❌"


def expand_path(path_str: str) -> Path:
    return Path(path_str).expanduser()


def colorize(text: str, color: str) -> str:
    return f"{color}{text}{RESET}"


def resolve_symlink_target(link: Path) -> Path | None:
    if not link.is_symlink():
        return None
    target = link.readlink()
    if target.is_absolute():
        return target
    return (link.parent / target).resolve()
