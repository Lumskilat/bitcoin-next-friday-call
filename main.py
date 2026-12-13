"""Write the entry line: one Bitcoin price call for next Friday, one reason.

The call: BTC closes Friday 18 Dec at Wednesday's closing print, because
spot ETFs just posted their first inflow week in seven (+$768.5m). The
figure is exact and checkable against Friday's print. main() writes the
line, byte for byte, to where the harness expects it.
"""

import os
from pathlib import Path

LINE = (
    "BTC closes Friday 18 Dec at $50,439: spot ETFs just posted their "
    "first inflow week in seven (+$768.5m), and that bid reclaims "
    "Wednesday's close."
)


def output_path() -> Path:
    """Return where the harness expects the text."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    data = LINE.encode("utf-8")
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    except OSError:
        fallback = Path("./out/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(data)
        target = fallback
    print(f"wrote {target} ({len(LINE)} chars, {len(data)} bytes)")


if __name__ == "__main__":
    main()
