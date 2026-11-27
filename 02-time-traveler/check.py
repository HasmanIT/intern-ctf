"""Prints the flag for "Time Traveler" once vault.txt is restored exactly.

Usage: python check.py [path/to/your/clone]     (default: ./work)
"""

import hashlib
import sys
from pathlib import Path

# A fingerprint of the right file, salted so it is not the flag.
EXPECTED = "dd25360a3f898f1da45a2f6ac8e488787431af464f63445900976c8d3f41e062"


def read_text(path: Path) -> str:
    raw = path.read_bytes()
    # Accept UTF-8 (with or without BOM) and UTF-16 (PowerShell's `>`), and any line endings.
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8-sig")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def main() -> int:
    clone = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent / "work")
    vault = clone / "vault.txt"
    if not (clone / ".git").exists():
        print(f"No git clone found at {clone}. Run:  git clone time-traveler.bundle work")
        return 1
    if not vault.exists():
        print(f"{vault} does not exist yet. Find it in the history and restore it.")
        return 1

    try:
        text = read_text(vault)
    except UnicodeDecodeError:
        print("vault.txt is not a text file I can read.")
        return 1

    if hashlib.sha256(b"time-traveler/verify\n" + text.encode("utf-8")).hexdigest() != EXPECTED:
        print("vault.txt is not right yet. It must match the last version before it was deleted, exactly.")
        return 1

    print("FLAG{" + hashlib.sha256(text.encode("utf-8")).hexdigest()[:12] + "}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
