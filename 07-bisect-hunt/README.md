# 07 · Bisect Hunt

Customers are being charged **one paisa too much** on some discounted items. Release `v1.0` was fine, and 39 commits later the test `test_rounds_down_to_whole_paise` fails. Nobody remembers changing the maths.

`bisect-hunt.bundle` is the whole repository packed into one file.

## Your task

Find the **first commit** where the tests fail, and write its hash to `answer.txt` in **this folder**. The short 7-character hash is fine.

```bash
git clone bisect-hunt.bundle work
cd work
python -m pytest -q                 # one test fails today
git log --oneline                   # 40 commits... checking each by hand is slow
```

`git bisect` does a binary search for you:

```bash
git bisect start HEAD v1.0          # bad commit first, then a good one
git bisect run python -m pytest -q  # let the tests decide good or bad at each step
git bisect reset                    # when you're done
```

Then, from this folder:

```bash
python check.py
```

Paste the `FLAG{...}` it prints into the test platform. You need Python 3.11+, `pytest` and git.

**Watch out:** commit messages can lie.
