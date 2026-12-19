#!/usr/bin/env python3
"""KDE Notes & Chords - standalone browser launcher (Windows, macOS, Linux).

Starts the tiny local server in prod/kde_sys and opens the game in your
default browser. No Deck Host and no install needed beyond Python 3.9+.

  python run-standalone.py
  python run-standalone.py --no-browser     # just serve, don't open a browser
  python run-standalone.py --port 43141     # use a different port

The server listens on 127.0.0.1 only and writes nothing outside this process.
"""

from __future__ import annotations

import argparse
import os
import sys
import threading
import webbrowser
from pathlib import Path

sys.dont_write_bytecode = True

ROM = Path(__file__).resolve().parent
KDE_SYS = ROM / "prod" / "kde_sys"
sys.path.insert(0, str(KDE_SYS))


def main() -> int:
    ap = argparse.ArgumentParser(description="Run KDE Notes & Chords in a browser.")
    ap.add_argument("--port", type=int, default=int(os.environ.get("KDE_PORT", "43140")))
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    if not (KDE_SYS / "index.html").is_file():
        print("KDE Notes & Chords: prod/kde_sys/index.html is missing", file=sys.stderr)
        return 1

    import server  # prod/kde_sys/server.py
    from http.server import ThreadingHTTPServer

    try:
        httpd = ThreadingHTTPServer(("127.0.0.1", args.port), server.Handler)
    except OSError as exc:
        print(f"KDE Notes & Chords: could not listen on port {args.port}: {exc}", file=sys.stderr)
        print("Try another port:  python run-standalone.py --port 43141", file=sys.stderr)
        return 1

    url = f"http://127.0.0.1:{args.port}/"
    print(f"KDE Notes & Chords  {url}")
    print("Press Ctrl+C to stop.")
    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nreels stopped")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
