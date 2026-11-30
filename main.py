#!/usr/bin/env python3
"""Fortune in One Breath.

Writes one single-sentence fortune cookie line of wisdom for a person
living in 2026 to /output/entry.txt.
"""

from pathlib import Path
import os

ENTRY = "Your attention is the only currency the feed cannot print more of."


def main() -> None:
    text = ENTRY.strip()
    # Gate (RULES: /output/entry.txt must be UTF-8 text of 1-80 chars,
    # not only whitespace).
    assert 1 <= len(text) <= 80, f"entry must be 1-80 chars, got {len(text)}"
    assert text and not text.isspace()
    # One sentence only: a single line, and no sentence terminator
    # anywhere except possibly one trailing terminator.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    body = text[:-1] if text[-1] in ".!?" else text
    assert not any(c in body for c in ".!?"), (
        "entry must be exactly one sentence, "
        "found a sentence terminator before the end"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
