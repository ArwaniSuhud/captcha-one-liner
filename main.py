"""Write one CAPTCHA one-liner to /output/entry.txt.

Deterministic, no network, no dependencies. The output directory comes
from MAKEFUN_OUTPUT_DIR and defaults to /output.
"""

import os

LINE = (
    "Please tick the box to prove you're not a robot. "
    "I already know you are \u2014 "
    "I just enjoy watching you ask permission to exist."
)


MAX_CHARS = 200


def validate_line(line: str) -> None:
    """Fail hard if the entry violates the competition's 1-200 char gate."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    length = len(line)
    if length < 1 or length > MAX_CHARS:
        raise ValueError(
            f"entry line is {length} chars, outside the 1-{MAX_CHARS} char gate"
        )


def main() -> None:
    validate_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
