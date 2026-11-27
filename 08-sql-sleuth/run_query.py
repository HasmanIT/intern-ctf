"""Runs query.sql (or any SQL you pass) against the shop database and prints the rows.

Usage:
    python run_query.py                      # runs query.sql
    python run_query.py "SELECT * FROM customers LIMIT 5"
    python run_query.py --schema             # shows the tables
"""

import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def connect() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "shop.sql").read_text(encoding="utf-8"))
    return db


def main() -> int:
    db = connect()
    if sys.argv[1:] == ["--schema"]:
        for (sql,) in db.execute("SELECT sql FROM sqlite_master WHERE type = 'table'"):
            print(sql, end=";\n\n")
        return 0
    sql = sys.argv[1] if len(sys.argv) > 1 else (HERE / "query.sql").read_text(encoding="utf-8")
    try:
        cur = db.execute(sql)
    except sqlite3.Error as exc:
        print(f"SQL error: {exc}")
        return 1
    cols = [d[0] for d in cur.description or []]
    rows = cur.fetchall()
    print(" | ".join(cols))
    for row in rows[:50]:
        print(" | ".join(str(v) for v in row))
    if len(rows) > 50:
        print(f"... {len(rows) - 50} more rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
