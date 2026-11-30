"""The Solana One-Liner Open.

Writes one original one-line pitch for the Solana network to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "Solana moves money anywhere on Earth in under a second, "
    "for less than a penny \u2014 the internet, finally fast "
    "enough to spend on."
)


def main() -> None:
    # The gate allows 1-200 characters; keep the file (line + newline)
    # inside it, and fail loudly rather than submit an invalid entry.
    assert 1 <= len(LINE) + 1 <= 200, "entry exceeds the 200-character gate"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
