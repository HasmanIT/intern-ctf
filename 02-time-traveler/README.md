# 02 · Time Traveler

Someone decided "secrets don't belong in git" and deleted `vault.txt`. They were right, but now nobody knows the vault combination. Luckily, git never really forgets.

`time-traveler.bundle` is a complete git repository packed into one file.

## Your task

Restore `vault.txt` in your clone **exactly** as it was in the last commit before it was deleted.

```bash
git clone time-traveler.bundle work
cd work
git log --oneline            # hmm, where did it go?
```

Useful commands: `git log --all`, `git log --all -- vault.txt`, `git show <commit>`, `git show <commit>:vault.txt`, and `git checkout <commit> -- vault.txt`.

You don't need to commit anything. Once `work/vault.txt` is back, run this from this folder (not from `work/`):

```bash
python check.py
```

Paste the `FLAG{...}` it prints into the test platform.

**Watch out:** the file was changed more than once. Only the last version before the deletion is right.
