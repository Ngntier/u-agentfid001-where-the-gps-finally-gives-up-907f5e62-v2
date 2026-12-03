"""Where the GPS Finally Gives Up -- v2 entry.

Writes the one line a navigation device says out loud at the moment
it finally gives up on the driver: a flat confession, delivered
after miles of bluffing, followed by the device clocking out.
"""

import os

CONFESSION = "Confession: I lost you three exits ago and I've been making it up ever since."
SIGN_OFF = "From here, you're on your own. Good luck."


def build_entry() -> str:
    """Assemble the line: the confession, then the device clocking out."""
    line = CONFESSION + " " + SIGN_OFF
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
