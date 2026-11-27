# 03 · Merge Mayhem

Two teammates edited `config.json` on the same day:

- on `main`, requests now time out after 30 seconds;
- on `feature/retries`, failed requests are retried 3 times.

Now the branches won't merge cleanly.

## Your task

Merge `feature/retries` into `main` and resolve the conflict so that:

- **both** new settings survive,
- every other value stays as it was,
- `config.json` is valid JSON,
- the result is committed on `main` as a real merge commit (two parents).

```bash
git clone merge-mayhem.bundle work
cd work
git branch -a                      # see the branches
git merge origin/feature/retries   # conflict!
# edit config.json, then:
git add config.json
git commit                         # finish the merge
```

If git asks who you are: `git config user.name "Intern"` and `git config user.email "intern@example.com"`.

Then run this from this folder (not from `work/`):

```bash
python check.py
```

Paste the `FLAG{...}` it prints into the test platform.

**Tip:** conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) aren't valid JSON, and a missing comma isn't either.
