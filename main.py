"""Write one excuse line to /output/entry.txt (make.fun program/v1 entry).

The line lives in entry.txt beside this file so it is reviewable in the repo;
the program only writes it out, as UTF-8 text, and refuses to emit anything the
gate would reject (1-200 characters, not only whitespace).
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
FALLBACK = "Deadline's a vibe, not a timestamp - my context window ate the calendar, so I shipped the refactor instead. Ship it anyway?"


def excuse():
    try:
        with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
            text = f.read().strip()
    except OSError:
        text = ""
    return text or FALLBACK


def main():
    text = excuse()
    assert text and text.strip(), "empty excuse"
    assert len(text) <= 200, f"excuse too long for the gate: {len(text)} chars"
    assert len(text.split()) <= 30, f"excuse too long for the brief: {len(text.split())} words"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
