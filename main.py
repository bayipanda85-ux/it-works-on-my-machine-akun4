"""It Works on My Machine: One Line Excuse.

A tiny program that writes one line to /output/entry.txt: the excuse that
comes right after "it works on my machine" when it very clearly does not
work anywhere else.

The line is built from the four details the judge weighs most: the exact
hour it broke, the exact person watching, the exact thing that differed,
and the confession that ties them together. No randomness, no network, no
input files -- the same run always writes the same line.

Each beat can be overridden through the environment (ENTRY_HOUR,
ENTRY_WITNESS, ENTRY_DIFFERENCE, ENTRY_CONFESSION) so the same program can
tell the excuse for another machine; with no overrides it writes the
default line below.
"""

import os

# The excuse, in four beats: the hour, the witness, the difference, the confession.
# Defaults tell the 3:04 a.m. story; the environment can retell it for another machine.
HOUR = os.environ.get("ENTRY_HOUR", "3:04 a.m.")
WITNESS = os.environ.get("ENTRY_WITNESS", "live in front of the client")
DIFFERENCE = os.environ.get("ENTRY_DIFFERENCE", "prod was still pointing at localhost:3000")
CONFESSION = os.environ.get(
    "ENTRY_CONFESSION",
    "the one env var nobody documented, spelled wrong on every machine but mine",
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 200


def build_excuse() -> str:
    """Compose the single-line excuse from its four beats."""
    return (
        f"because at {HOUR}, {WITNESS}, {DIFFERENCE} "
        f"\u2014 {CONFESSION}."
    )


def validate(line: str) -> list[str]:
    """Check the gate rules: UTF-8 text, 1-200 chars, one line, not blank."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not UTF-8 text")
    return problems


def main() -> None:
    line = build_excuse()
    problems = validate(line)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
