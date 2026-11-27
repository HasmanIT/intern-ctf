"""Prints the flag for "SQL Sleuth" once query.sql returns the right rows.

Usage: python check.py
"""

import hashlib
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
# A fingerprint of the right result, salted so it is not the flag.
EXPECTED = "587d3f35da514c7adff0b48b7ed014906d1fc215d2218f61644fe674b99f8b62"


def main() -> int:
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "shop.sql").read_text(encoding="utf-8"))
    try:
        rows = db.execute((HERE / "query.sql").read_text(encoding="utf-8")).fetchall()
    except sqlite3.Error as exc:
        print(f"query.sql has an SQL error: {exc}")
        return 1
    except sqlite3.Warning as exc:
        print(f"query.sql must be a single SELECT statement: {exc}")
        return 1

    if len(rows) != 3 or any(len(r) != 2 for r in rows):
        print(f"query.sql must return exactly 3 rows of (name, total); it returned {len(rows)} row(s).")
        return 1
    try:
        canonical = "".join(f"{str(name).strip()}|{float(total):.2f}\n" for name, total in rows)
    except (TypeError, ValueError):
        print("The second column must be a number (the total in rupees).")
        return 1

    if hashlib.sha256(b"sql-sleuth/verify\n" + canonical.encode()).hexdigest() != EXPECTED:
        print("Not quite. Check which orders count, which dates are in March, which price to use, the units and the order.")
        return 1
    print("FLAG{" + hashlib.sha256(canonical.encode()).hexdigest()[:12] + "}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
