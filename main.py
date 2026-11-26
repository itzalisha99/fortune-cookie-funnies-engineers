"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one original fortune-cookie line for a software engineer to
/output/entry.txt. The line must be UTF-8 text of 1 to 120 characters.
"""

import os

FORTUNE = "Your lucky numbers are the line numbers where the bug is not."


def validate(text):
    """Mirror the bounty gate: UTF-8 text, 1-120 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # A real round-trip check: the text must survive UTF-8 encoding and
    # decoding byte for byte, which is what the gate's UTF-8 check means.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must be valid UTF-8")
    if len(text) > 120:
        raise ValueError("entry must be 120 characters or fewer")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(FORTUNE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE)
    # Read it back and prove the file on disk is exactly the fortune.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != FORTUNE:
        raise ValueError("written entry does not match the fortune")
    print("wrote %d characters to %s" % (len(FORTUNE), path))


if __name__ == "__main__":
    main()
