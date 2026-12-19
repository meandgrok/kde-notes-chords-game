#!/usr/bin/env python3
"""KDE Notes & Chords -> Deck Host.

Opens the pocket machine in a Deck Host window (800x600 by default).

Finding the Deck Host (first match wins):
  1. the KDE_DECK_HOST environment variable (full path to deck_host.py)
  2. this ROM dropped into ROM DECK's roms/ folder:  <ROM DECK>/shell/deck_host.py
  3. this ROM cloned next to ROM DECK:  ../rom-deck-surface/shell/deck_host.py

No Deck Host? Run it in a browser instead:  python run-standalone.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

PROD = Path(__file__).resolve().parent
ROM = PROD.parent
KDE_SYS = PROD / "kde_sys"


def _ancestors(path: Path, depth: int = 4) -> list[Path]:
    out = [path]
    for _ in range(depth):
        if out[-1].parent == out[-1]:
            break
        out.append(out[-1].parent)
    return out


def find_deck_host() -> Path | None:
    env = os.environ.get("KDE_DECK_HOST", "").strip()
    if env:
        p = Path(env).expanduser()
        return p if p.is_file() else None
    candidates: list[Path] = []
    for base in _ancestors(ROM):
        candidates.append(base / "shell" / "deck_host.py")
        for name in ("rom-deck-surface", "ROM_DECK"):
            candidates.append(base / name / "shell" / "deck_host.py")
    for c in candidates:
        if c.is_file():
            return c
    return None


def main() -> int:
    if not (KDE_SYS / "server.py").is_file():
        print("KDE Notes & Chords: server missing", file=sys.stderr)
        return 1
    deck_host = find_deck_host()
    if deck_host is None:
        env = os.environ.get("KDE_DECK_HOST", "").strip()
        if env:
            print(f"KDE Notes & Chords: KDE_DECK_HOST is set but deck_host.py was not found at: {env}", file=sys.stderr)
        else:
            print(
                "KDE Notes & Chords could not find the Deck Host window runtime (shell/deck_host.py).\n"
                "Put this folder inside ROM DECK's roms/ folder, clone ROM DECK next to it,\n"
                "or set KDE_DECK_HOST to the full path of ROM DECK's shell/deck_host.py.\n"
                "Or play it in a browser:  python run-standalone.py",
                file=sys.stderr,
            )
        return 1
    # Pocket machine — not full desk glass. 800×600 fits the strip + case file.
    profile = os.environ.get("DECK_HOST_PROFILE", "desk").strip() or "desk"
    width = os.environ.get("KDE_WIDTH", "800")
    height = os.environ.get("KDE_HEIGHT", "600")
    # In-process ROM serve — same path the itch pack uses (no extra Python).
    cmd = [
        sys.executable,
        str(deck_host),
        "--title",
        "KDE Notes & Chords",
        "--profile",
        profile,
        "--width",
        str(width),
        "--height",
        str(height),
        "--rom-dir",
        str(KDE_SYS),
    ]
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    print("KDE Notes & Chords · CO.KDE-001-INSTR · Deck Host 800×600")
    return subprocess.call(cmd, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
