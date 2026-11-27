"""Pre-flight check for "Knock Knock".

This challenge's flag comes from the server itself (POST /unlock), not from this script.
check.py only confirms your setup is ready and never prints a flag.

Usage: python check.py
"""

import importlib.util
import sys
from pathlib import Path


def main() -> int:
    if sys.version_info < (3, 11):
        print(f"You need Python 3.11+; this is {sys.version.split()[0]}.")
        return 1

    missing = [m for m in ("fastapi", "uvicorn") if importlib.util.find_spec(m) is None]
    if missing:
        print("Missing packages: " + ", ".join(missing))
        print("Install them with:  python -m pip install -r requirements.txt")
        return 1

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import app  # noqa: F401
    except Exception as exc:  # noqa: BLE001
        print(f"app.py does not import: {exc}")
        return 1

    print("Setup OK. Start the server with:")
    print("  python -m uvicorn app:app --port 8000")
    print("then open http://127.0.0.1:8000/docs. The flag comes from POST /unlock.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
