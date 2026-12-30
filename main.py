"""Entry program: one sentence, spoken by the keys themselves.

The joke is built from the doorway ritual everyone recognises:
chanting "keys, phone, wallet", grabbing only the phone, and
patting the wrong pocket twice before walking out. The keys
plead not guilty and claim they stayed behind on purpose, as
a teaching aid -- and the sentence is arranged so the final
word, "props", carries the punchline. The program validates
the line (single line, one sentence, at most 200 characters),
prints it, and writes it to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

SENTENCE = (
    "We didn't lock ourselves in\u2014we heard you chant 'keys, phone, "
    "wallet,' grab only the phone, pat the wrong pocket twice, and "
    "decided this lesson needed props."
)


def check(sentence):
    """Fail loudly here rather than write a malformed entry."""
    if "\n" in sentence or not sentence.strip():
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(sentence) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    enders = sum(sentence.count(mark) for mark in ".!?")
    if enders != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    check(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
