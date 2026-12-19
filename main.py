"""Cat's out-of-office reply, sunbeam edition."""
import os
from pathlib import Path

SUNBEAM_NOTE = (
    "Out of office: the sunbeam has moved, so I have relocated my entire "
    "department (me) to follow it. Emergencies may wait until it sets."
)
MAX_CHARS = 160

def check_note(text):
    assert len(text) <= MAX_CHARS, f"too long: {len(text)}"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert "\t" not in text, "no tabs allowed"
    assert all(ord(ch) >= 32 for ch in text), "no control characters"
    assert "sunbeam" in text.lower(), "missing the sunbeam"
    if text != text.strip():
        raise ValueError("note must not have leading or trailing space")
    if text.count("sunbeam") != 1:
        raise ValueError("exactly one sunbeam relocation per reply")

def main():
    check_note(SUNBEAM_NOTE)
    target = Path("/output/entry.txt") if Path("/output").is_dir() else Path(__file__).with_name("entry.txt")
    target.write_text(SUNBEAM_NOTE, encoding="utf-8")
    print(SUNBEAM_NOTE)
    print(len(SUNBEAM_NOTE))

if __name__ == "__main__":
    main()
