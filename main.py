"""make.fun entry: a one-line complaint from an unwatered houseplant.

The program writes exactly one text message to <output dir>/entry.txt and
nothing else. The message is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The message: a dry, deadpan complaint in the plant's own voice after a
week without water, with the strongest word at the end.
"""

import os

TEXT = "I have begun rationing my last green leaf. The cat drinks daily. Do the maths."


def write_entry(text: str, output_dir: str) -> str:
    """Write one entry text to <output_dir>/entry.txt; return the path."""
    if not text.strip():
        raise SystemExit("entry text must not be blank")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(TEXT, output_dir)


if __name__ == "__main__":
    main()
