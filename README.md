# intern-ctf

Small capture-the-flag challenges for the intern test platform. Each one takes about 8 minutes.

| Folder | Challenge | You'll practise |
| --- | --- | --- |
| `01-missing-paisa` | The Missing Paisa | debugging, `pytest`, money without floats |
| `02-time-traveler` | Time Traveler | `git log --all`, `git show`, restoring files |
| `03-merge-mayhem` | Merge Mayhem | merge conflicts, valid JSON |
| `04-knock-knock` | Knock Knock | running an API, reading `/docs`, headers and JSON bodies |
| `05-log-detective` | Log Detective | parsing logs, counting with Python or the shell |
| `06-pagination-panic` | Pagination Panic | off-by-one bugs, `pytest` |
| `07-bisect-hunt` | Bisect Hunt | `git bisect`, finding the commit that broke things |
| `08-sql-sleuth` | SQL Sleuth | joins, filtering, grouping in SQL |

## How it works

1. Clone this repo once: `git clone https://github.com/HasmanIT/intern-ctf.git`. Already have it? Run `git pull`.
2. Open the folder your test question points to and read its `README.md`.
3. Solve it on your own machine. Don't push anything.
4. Run `python check.py` in that folder. When it's solved, it prints `FLAG{...}`. For challenge 04, the server gives you the flag.
5. Paste the flag into the test platform. 🎉

You need Python 3.11+ and git. Challenges 01, 06 and 07 need `pytest` (`python -m pip install pytest`). Challenge 04 needs `fastapi` and `uvicorn` (see its `requirements.txt`). Everything else uses only the standard library.
