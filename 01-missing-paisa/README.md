# 01 · The Missing Paisa

Three friends split a Rs 100.00 dinner with our bill-splitting app. Each paid what it said, and the restaurant came up **one paisa short**.

`splitter.py` splits bills using floats. Three of its `pytest` tests fail.

## Your task

Fix `split_bill` in `splitter.py` so that the shares:

- add up **exactly** to the bill,
- differ from each other by at most one paisa,
- are listed largest first (leftover paise go to the first people).

Keep the function's name, arguments and return type (a list of strings like `"33.34"`).

## Run it

```bash
python -m pip install pytest   # once
python -m pytest -q            # see what fails
python check.py                # prints your flag once it's fixed
```

Paste the `FLAG{...}` that `check.py` prints into the test platform.

**Rules:** Python 3.11+ and the standard library only. Don't edit the tests or `check.py`.
