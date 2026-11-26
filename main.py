"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, as recorded by a cat, to /output/entry.txt
(the grader's output path) and prints it to stdout. Pure standard library,
fully deterministic: the same greeting on every run.
"""

from pathlib import Path

GREETING = "You've reached Mochi. I'm pushing your glass off the table. Leave a message after the beep — I'll knock that off too."


def output_path():
    """Return the grader's output file, falling back to a local copy."""
    preferred = Path("/output/entry.txt")
    if preferred.parent.is_dir():
        return preferred
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main():
    """Write the greeting to the output file and print it."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(GREETING, encoding="utf-8")
    print(GREETING)


if __name__ == "__main__":
    main()
