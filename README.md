# intern-ctf

Small capture-the-flag challenges for the intern test platform. Each one takes about 8 minutes.

| Folder | Challenge | You'll practise |
| --- | --- | --- |
| `01-missing-paisa` | The Missing Paisa | debugging, `pytest`, money without floats |
| `02-time-traveler` | Time Traveler | `git log --all`, `git show`, restoring files |
| `03-merge-mayhem` | Merge Mayhem | merge conflicts, valid JSON |
| `04-knock-knock` | Knock Knock | running an API, reading `/docs`, headers and JSON bodies |

## How it works

1. Clone this repo once: `git clone https://github.com/HasmanIT/intern-ctf.git`
2. Open the folder your test question points to and read its `README.md`.
3. Solve it on your own machine. Don't push anything.
4. Run `python check.py` in that folder. When it's solved, it prints `FLAG{...}`. For challenge 04, the server gives you the flag.
5. Paste the flag into the test platform. 🎉

You need Python 3.11+ and git. Challenge 01 needs `pytest`, and challenge 04 needs `fastapi` and `uvicorn` (see its `requirements.txt`).
