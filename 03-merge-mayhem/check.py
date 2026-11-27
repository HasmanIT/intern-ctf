"""Prints the flag for "Merge Mayhem" once the merge is committed on main correctly.

Usage: python check.py [path/to/your/clone]     (default: ./work)
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

REQUIRED_KEYS = ("retries", "timeout_seconds")
# A fingerprint of the right config, salted so it is not the flag.
EXPECTED = "44982653e13b0390edb475c31423f99c2abaf01b402e8506d88f4204e6eef861"


def git(clone: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, timeout=5)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"git {' '.join(args)} failed")
    return result.stdout


def config_at(clone: Path, rev: str) -> dict:
    return json.loads(git(clone, "show", f"{rev}:config.json"))


def main() -> int:
    clone = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent / "work")
    if not (clone / ".git").exists():
        print(f"No git clone found at {clone}. Run:  git clone merge-mayhem.bundle work")
        return 1

    try:
        branch = git(clone, "rev-parse", "--abbrev-ref", "HEAD").strip()
        if branch != "main":
            print(f"You are on '{branch}'. The merge must be committed on main.")
            return 1

        parents = git(clone, "rev-list", "--parents", "-n", "1", "HEAD").split()[1:]
        if len(parents) != 2:
            print("The latest commit on main is not a merge commit with two parents. Merge the other branch and commit.")
            return 1

        sides = []
        for parent in parents:
            cfg = config_at(clone, parent)
            sides.append(tuple(k in cfg for k in REQUIRED_KEYS))
        if sorted(sides) != [(False, True), (True, False)]:
            print("The merge commit's parents are not main and the branch that adds retries.")
            return 1

        try:
            merged = config_at(clone, "HEAD")
        except json.JSONDecodeError as exc:
            print(f"config.json in your merge commit is not valid JSON: {exc}")
            return 1
    except RuntimeError as exc:
        print(f"git error: {exc}")
        return 1

    if not isinstance(merged, dict):
        print("config.json must contain a JSON object.")
        return 1
    missing = [k for k in REQUIRED_KEYS if k not in merged]
    if missing:
        print("The merged config.json lost: " + ", ".join(missing))
        return 1

    canonical = json.dumps(merged, sort_keys=True, separators=(",", ":"))
    if hashlib.sha256(b"merge-mayhem/verify\n" + canonical.encode()).hexdigest() != EXPECTED:
        print("Both keys are there, but some value differs from the two branches. Keep every value as it was.")
        return 1

    print("FLAG{" + hashlib.sha256(canonical.encode()).hexdigest()[:12] + "}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
