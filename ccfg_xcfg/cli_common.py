from pathlib import Path

BRIGHT_GREEN = "\033[1;92m"
BRIGHT_BLUE = "\033[1;94m"
BRIGHT_YELLOW = "\033[1;93m"
RESET = "\033[0m"


def expand_path(path_str: str) -> Path:
    return Path(path_str).expanduser()
