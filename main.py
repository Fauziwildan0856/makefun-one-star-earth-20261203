"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt and verifies it against
the kit's gate: UTF-8 text, 1 to 250 characters, at most two sentences.
Standard library only.
"""

import os

ENTRY = (
    "I waited forty minutes in a queue that moved slower than my home "
    "planet's orbit, then paid extra for the privilege of standing in it. "
    "One star; would not visit again."
)

MAX_CHARS = 250
MAX_SENTENCES = 2


def sentence_count(text: str) -> int:
    """Count sentences by splitting on '. ' and the trailing period."""
    stripped = text.strip().rstrip(".")
    if not stripped:
        return 0
    return len(stripped.split(". "))


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)

    text = ENTRY.strip()
    chars = len(text)
    sentences = sentence_count(text)
    if not 1 <= chars <= MAX_CHARS:
        raise SystemExit(f"entry is {chars} chars, must be 1-{MAX_CHARS}")
    if sentences > MAX_SENTENCES:
        raise SystemExit(f"entry is {sentences} sentences, must be at most {MAX_SENTENCES}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read back and verify the delivered file itself: same text, and the
    # gate counts (chars, sentences, single line) re-derived from the file.
    with open(path, "r", encoding="utf-8") as f:
        read_back = f.read()
    if read_back != text:
        raise SystemExit("read-back mismatch")
    if len(read_back) != chars or sentence_count(read_back) != sentences:
        raise SystemExit("read-back gate counts differ")
    if "\n" in read_back or "\r" in read_back:
        raise SystemExit("delivered entry must be a single line")
    print(f"wrote {path}: {chars} chars, {sentences} sentences")
    print(read_back)


if __name__ == "__main__":
    main()
