"""One Line, No Mercy: Roast Your Wi-Fi.

Writes the Wi-Fi roast, one line, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR). Stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    "My Wi-Fi shows full bars and delivers nothing \u2014 "
    "a restaurant with a packed menu and an empty kitchen, "
    "and I\u2019m the only customer still tipping."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    assert "\n" not in text, "entry must be a single line"
    assert "  " not in text, "entry has a doubled space"
    assert text.endswith("."), "entry must end on a full stop"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the grader runs this in a sandbox of its own, so
    # confirm the file on disk is exactly the line we meant to ship.
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt on disk differs from ENTRY"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
