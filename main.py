"""SOL Tomorrow: The Sharpest Call Wins — entry program.

One definite forecast: Solana's price tomorrow, the market thesis
behind it, and the invalidation level that would prove it wrong.
The program writes exactly that call to /output/entry.txt.
Pass a path as the first argument to write somewhere else instead,
which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_TEXT = (
    "SOL closes tomorrow at $66. November's jobs miss lifts Fed cut odds "
    "and risk appetite returns to a SOL that has already flushed weak "
    "hands at $63. A daily close below $60 breaks the range low and "
    "invalidates the call."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 217 characters, inside the 1-300 character gate. SOL was $63.04 at
# 19:04 UTC on 4 December 2026 when the call was written; $66 is a
# 4.7% bounce, $60 the range low to watch.


def build_entry() -> str:
    """Return the entry text, enforcing the character gate."""
    text = ENTRY_TEXT
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-300")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main(argv: list[str]) -> None:
    text = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main(sys.argv)
