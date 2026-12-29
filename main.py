"""One-sentence entry: the excuse the keys themselves would make.

The keys plead not guilty with evidence. Everyone knows the
doorway chant -- "keys, phone, wallet" -- and the pocket-pat
dance that follows it, so the joke needs no setup: the owner
said the words, grabbed only the phone, patted the wrong
pocket twice, and walked out anyway. The keys' defence is
that staying on the hook was a teaching aid, and the last
word, "props", is where the laugh is meant to land. The line
is a single sentence well inside the 200-character gate.
"""

import os

LINE = (
    "We didn't lock ourselves in\u2014we heard you chant 'keys, phone, "
    "wallet,' grab only the phone, pat the wrong pocket twice, and "
    "decided this lesson needed props."
)


def main():
    # Guards: fail loudly here rather than write a malformed entry.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    assert LINE.strip(), "entry must not be only white space"
    enders = sum(LINE.count(mark) for mark in ".!?")
    assert enders == 1 and LINE.endswith("."), "entry must be one sentence"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
