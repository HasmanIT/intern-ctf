"""Prints the flag for "Pagination Panic" once paginate() is fixed.

Usage: python check.py
"""

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

CASES = [(n, per_page) for n in (0, 1, 7, 10, 23, 40, 99) for per_page in (1, 3, 10, 25)]


def check_case(paginate, n: int, per_page: int, out: list, errors: list) -> None:
    items = [f"r{i}" for i in range(n)]
    seen = []
    page = 1
    while True:
        res = paginate(items, page, per_page)
        if not isinstance(res, dict) or set(res) != {"items", "page", "total_pages", "has_next"}:
            errors.append(f"paginate(..., {page}, {per_page}) must return a dict with items, page, total_pages, has_next")
            return
        expected_pages = -(-n // per_page)
        if res["total_pages"] != expected_pages:
            errors.append(f"{n} items, {per_page} per page: total_pages is {res['total_pages']}, expected {expected_pages}")
            return
        if len(res["items"]) > per_page:
            errors.append(f"{n} items, {per_page} per page: page {page} has {len(res['items'])} items")
            return
        if res["has_next"] is not (page < expected_pages):
            errors.append(f"{n} items, {per_page} per page: has_next is wrong on page {page}")
            return
        out.append(f"{n}/{per_page}/{page}:{len(res['items'])}:{int(res['has_next'])}")
        seen.extend(res["items"])
        if page >= max(expected_pages, 1):
            break
        page += 1
    if seen != items:
        errors.append(f"{n} items, {per_page} per page: walking every page does not give each item exactly once, in order")
    past = paginate(items, max(expected_pages, 1) + 2, per_page)
    if past["items"] or past["has_next"]:
        errors.append(f"{n} items, {per_page} per page: a page past the end must be empty with has_next False")


def main() -> int:
    try:
        from paginate import paginate
    except Exception as exc:  # noqa: BLE001
        print(f"Could not import paginate.py: {exc}")
        return 1

    out, errors = [], []
    for n, per_page in CASES:
        try:
            check_case(paginate, n, per_page, out, errors)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{n} items, {per_page} per page raised {type(exc).__name__}: {exc}")
    for bad in ((0, 10), (1, 0)):
        try:
            paginate([1, 2, 3], *bad)
            errors.append(f"paginate(items, {bad[0]}, {bad[1]}) must raise ValueError")
        except ValueError:
            pass

    if errors:
        print("Not solved yet:")
        for e in errors[:5]:
            print("  -", e)
        if len(errors) > 5:
            print(f"  ... and {len(errors) - 5} more")
        return 1

    canonical = json.dumps(out)
    print("FLAG{" + hashlib.sha256(canonical.encode()).hexdigest()[:12] + "}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
