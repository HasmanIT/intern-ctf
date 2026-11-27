"""Prints the flag for "Log Detective" once answer.txt is right.

answer.txt must contain one line:  <ip address> <number of failed logins>
Usage: python check.py
"""

import hashlib
import ipaddress
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
# A fingerprint of the right answer, salted so it is not the flag.
EXPECTED = "c98686083e761258bfca3caa98498a643a423e53826cddf855a5098364df2720"


def main() -> int:
    path = HERE / "answer.txt"
    if not path.exists():
        print("Create answer.txt containing:  <ip address> <count>   e.g.  10.0.0.1 12")
        return 1
    raw = path.read_bytes()
    text = raw.decode("utf-16") if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else raw.decode("utf-8-sig")
    m = re.fullmatch(r"\s*(\S+)\s+(\d+)\s*", text)
    if not m:
        print("answer.txt must be one line:  <ip address> <count>")
        return 1
    try:
        ip = str(ipaddress.ip_address(m.group(1)))
    except ValueError:
        print(f"{m.group(1)!r} is not an IP address.")
        return 1
    canonical = f"{ip} {int(m.group(2))}"

    if hashlib.sha256(b"log-detective/verify\n" + canonical.encode()).hexdigest() != EXPECTED:
        print("Not quite. Check the time window, the endpoint, the status code and your count.")
        return 1
    print("FLAG{" + hashlib.sha256(canonical.encode()).hexdigest()[:12] + "}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
