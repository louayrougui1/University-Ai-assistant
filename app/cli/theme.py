import os
import sys


def _colors_enabled() -> bool:
    if os.getenv("NO_COLOR") is not None:
        return False

    if not sys.stdout.isatty():
        return False

    if os.name == "nt":
        try:
            import colorama

            colorama.just_fix_windows_console()
        except Exception:
            # Fallback: enable ANSI escape processing on Windows consoles.
            os.system("")

    return True


def _unicode_box_supported() -> bool:
    encoding = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        "╭─╮│╰╯".encode(encoding)
    except (UnicodeEncodeError, LookupError):
        return False
    return True


_COLOR = _colors_enabled()

if _unicode_box_supported():
    TOP_LEFT, TOP_RIGHT = "╭", "╮"
    BOTTOM_LEFT, BOTTOM_RIGHT = "╰", "╯"
    HORIZONTAL, VERTICAL = "─", "│"
else:
    TOP_LEFT = BOTTOM_LEFT = "+"
    TOP_RIGHT = BOTTOM_RIGHT = "+"
    HORIZONTAL, VERTICAL = "-", "|"

RESET = "\033[0m" if _COLOR else ""
BOLD = "\033[1m" if _COLOR else ""
DIM = "\033[2m" if _COLOR else ""

CYAN = "\033[36m" if _COLOR else ""
BRIGHT_CYAN = "\033[96m" if _COLOR else ""
GREEN = "\033[32m" if _COLOR else ""
BRIGHT_GREEN = "\033[92m" if _COLOR else ""
YELLOW = "\033[33m" if _COLOR else ""
BRIGHT_YELLOW = "\033[93m" if _COLOR else ""
RED = "\033[31m" if _COLOR else ""
BRIGHT_RED = "\033[91m" if _COLOR else ""
WHITE = "\033[97m" if _COLOR else ""

# Semantic styles used across the CLI.
USER_STYLE = (BOLD, BRIGHT_CYAN)
ASSISTANT_STYLE = (BOLD, BRIGHT_GREEN)
ACCENT_STYLE = (BRIGHT_CYAN,)
TITLE_STYLE = (BOLD, WHITE)
HINT_STYLE = (DIM,)
OPTION_STYLE = (BOLD, BRIGHT_YELLOW)
ERROR_STYLE = (BOLD, BRIGHT_RED)
INFO_STYLE = (YELLOW,)
SUCCESS_STYLE = (BOLD, BRIGHT_GREEN)


def style(text: str, *codes: str) -> str:
    return f"{''.join(codes)}{text}{RESET}"


def prompt(text: str, *codes: str) -> str:
    return style(text, *codes)


def header(title: str, width: int = 46) -> str:
    """Return a box-drawn header block with the title centered inside."""
    width = max(width, len(title) + 4)
    inner = width - 2

    left_top = style(TOP_LEFT, *ACCENT_STYLE)
    right_top = style(TOP_RIGHT, *ACCENT_STYLE)
    left_mid = style(VERTICAL, *ACCENT_STYLE)
    right_mid = style(VERTICAL, *ACCENT_STYLE)
    left_bottom = style(BOTTOM_LEFT, *ACCENT_STYLE)
    right_bottom = style(BOTTOM_RIGHT, *ACCENT_STYLE)
    horizontal = style(HORIZONTAL * inner, *ACCENT_STYLE)

    top = left_top + horizontal + right_top
    middle = left_mid + style(title.center(inner), *TITLE_STYLE) + right_mid
    bottom = left_bottom + horizontal + right_bottom

    return "\n" + "\n".join([top, middle, bottom])
