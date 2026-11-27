# 06 · Pagination Panic

Customers say the catalogue **skips the first ten products** and **never shows the last few**. Somebody wrote `paginate()` in a hurry.

## Your task

Fix `paginate` in `paginate.py` so that:

- pages are numbered **from 1**, and page 1 starts with the first item;
- `total_pages` counts a last, partly full page (and is `0` when there are no items);
- `has_next` is `True` exactly when there is a page after this one;
- a page past the end returns no items;
- `page < 1` or `per_page < 1` raises `ValueError`.

## Run it

```bash
python -m pip install pytest   # once
python -m pytest -q            # three tests fail
python check.py                # prints your flag once it's fixed
```

Paste the `FLAG{...}` that `check.py` prints into the test platform.

**Rules:** Python 3.11+ and the standard library only. Don't edit the tests or `check.py`.
