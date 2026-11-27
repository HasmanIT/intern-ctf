"""Prints the flag for "The Missing Paisa" once split_bill is fixed.

Usage: python check.py
"""

import hashlib
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

BILLS = [
    ("100.00", 3),
    ("0.10", 3),
    ("1000000.07", 7),
    ("999.99", 4),
    ("1.00", 6),
    ("12345.67", 9),
    ("0.01", 2),
    ("250.00", 8),
    ("73.31", 11),
    ("5000.05", 13),
]


def problems_with(total: str, people: int, shares) -> list[str]:
    if not isinstance(shares, list) or len(shares) != people:
        return [f"split_bill({total!r}, {people}) must return a list of {people} shares"]
    try:
        values = [Decimal(s) for s in shares]
    except (InvalidOperation, TypeError):
        return [f"split_bill({total!r}, {people}) returned something that is not a money string"]
    errors = []
    if any(not isinstance(s, str) or len(s.split(".")[-1]) != 2 or "." not in s for s in shares):
        errors.append(f"split_bill({total!r}, {people}): every share needs exactly two decimals")
    if sum(values) != Decimal(total):
        errors.append(f"split_bill({total!r}, {people}): shares add up to {sum(values)}, not {total}")
    if max(values) - min(values) > Decimal("0.01"):
        errors.append(f"split_bill({total!r}, {people}): shares differ by more than one paisa")
    if values != sorted(values, reverse=True):
        errors.append(f"split_bill({total!r}, {people}): shares must be listed largest first")
    return errors


def main() -> int:
    try:
        from splitter import split_bill
    except Exception as exc:  # noqa: BLE001 - show any import problem to the intern
        print(f"Could not import splitter.py: {exc}")
        return 1

    lines, errors = [], []
    for total, people in BILLS:
        try:
            shares = split_bill(total, people)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"split_bill({total!r}, {people}) raised {type(exc).__name__}: {exc}")
            continue
        errors.extend(problems_with(total, people, shares))
        lines.append(f"{total}/{people}={','.join(map(str, shares))}")

    if errors:
        print("Not solved yet:")
        for e in errors[:5]:
            print("  -", e)
        if len(errors) > 5:
            print(f"  ... and {len(errors) - 5} more")
        return 1

    canonical = "\n".join(lines) + "\n"
    print("FLAG{" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12] + "}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
