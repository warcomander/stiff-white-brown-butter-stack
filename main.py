#!/usr/bin/env python3
"""Write the one-line pancake recipe entry to /output/entry.txt.

The recipe wins on completeness and one memorable trick: a stated
250g-flour-to-300ml-buttermilk ratio, baking powder plus soda paired
with buttermilk's acid, a 10-minute rest, medium-low heat, the sharp
"bubbles stay open" flip cue, and a stiff-whipped egg white folded in
after the rest (with brown butter in the pan) for a tall, tender stack.
Standard library only, fully offline, identical output on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Whisk 250g flour, 2 tsp baking powder, 1/2 tsp soda, tbsp sugar "
    "into 300ml buttermilk and yolk, rest 10 min, fold in "
    "stiff-whipped white, fry medium-low in brown butter, flip when "
    "bubbles stay open."
)


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text of 1-200 chars, one line, no padding."""
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.strip() == text, "entry has leading/trailing padding"
    assert text.strip(), "entry is only white space"
    for bad in ("\n", "\r", "\t"):
        assert bad not in text, f"entry contains {bad!r}"
    # One sentence only: a single closing period, no sentence break inside.
    assert text.endswith(".") and ". " not in text, "entry is not one sentence"
    # UTF-8 round-trip must be lossless.
    assert text.encode("utf-8").decode("utf-8") == text


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)  # exact bytes, no trailing newline
    read_back = target.read_bytes()
    assert read_back == data, "read-back bytes differ from entry"
    assert len(read_back.decode("utf-8")) == len(ENTRY) == 198
    assert not read_back.endswith(b"\n")


if __name__ == "__main__":
    main()
