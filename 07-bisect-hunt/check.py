"""Prints the flag for "Bisect Hunt" once answer.txt names the first bad commit.

answer.txt must contain the commit hash (the short 7-character form is fine).
Usage: python check.py [path/to/your/clone]     (default: ./work)
"""

import hashlib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# A fingerprint of the right commit, salted so it is not the flag.
EXPECTED = "002eb37cdf444c8db2c2b0f715d5025637a07b28295eccbcfccaeccf172b6121"


def main() -> int:
    clone = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "work"
    if not (clone / ".git").exists():
        print(f"No git clone found at {clone}. Run:  git clone bisect-hunt.bundle work")
        return 1
    path = HERE / "answer.txt"
    if not path.exists():
        print("Create answer.txt (in this folder, not in work/) containing the first bad commit's hash.")
        return 1
    raw = path.read_bytes()
    text = raw.decode("utf-16") if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else raw.decode("utf-8-sig")
    m = re.search(r"\b[0-9a-fA-F]{7,40}\b", text)
    if not m:
        print("answer.txt must contain a commit hash (at least 7 hex characters).")
        return 1

    res = subprocess.run(["git", "-C", str(clone), "rev-parse", "--verify", "--quiet", f"{m.group(0)}^{{commit}}"],
                         capture_output=True, text=True, timeout=5)
    if res.returncode != 0:
        print(f"{m.group(0)} is not a commit in your clone.")
        return 1
    full = res.stdout.strip().lower()

    if hashlib.sha256(b"bisect-hunt/verify\n" + full.encode()).hexdigest() != EXPECTED:
        print("That commit isn't the first bad one. Is the test still passing at its parent?")
        return 1
    print("FLAG{" + hashlib.sha256(full.encode()).hexdigest()[:12] + "}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
