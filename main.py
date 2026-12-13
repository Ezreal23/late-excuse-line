#!/usr/bin/env python3
"""Write the one-line entry for the make.fun late-excuse bounty."""

import os
from pathlib import Path

LINE = (
    "I spent twenty minutes in the stairwell rehearsing this excuse, "
    "and it was funnier before I said it out loud."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    # Read back and validate the exact gate requirements.
    raw = entry_path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n"), "entry must end with a newline"
    assert not text.endswith("\n\n"), "entry must have exactly one trailing newline"
    body = text[:-1]
    assert "\n" not in body and "\r" not in body, "entry must be a single line"
    assert 1 <= len(body) <= 200, f"entry length {len(body)} outside 1-200"
    assert body == LINE, "read-back does not match the intended line"
    print(f"Wrote {len(body)} characters to {entry_path}")


if __name__ == "__main__":
    main()
