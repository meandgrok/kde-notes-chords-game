![KDE NOTES & CHORDS](header.png)

# KDE Notes & Chords

**Early-stage production — playable**

A 15-key offline pocket detective chord machine from KDE Fugue Inc. (SKU `CO.KDE-001-INSTR`), shared as part of [me & grok](https://github.com/meandgrok), the ALICE_BOX Pocket ROMs collection. It was once known as *Instrumental Stories*, an old FUGUE games door.

## What it is

One horizontal strip of 15 keys sits under a manila case folder at the Office at 78 K Street. Press **PLAY** to spin the strip. Each key's position on the strip is a musical note, and when four or more keys land on the same symbol, the matching keys light up and play a **chord** through Tone.js, and a scrap of the case drops into the folder: a clue, a hint, a feeling, or a key piece of evidence.

Cases walk in one at a time: *The Smudged Man*, *The Unattended Reservation*, *The Man Who Never Left*, and *The Import That Waited*. Each match moves the story forward until the case closes, and the scraps can be dragged around the folder like papers on a desk. **SOUND** toggles the audio.

It is fully self-contained and works offline: Tone.js and all the fonts ship inside the repository, with no CDN and no network calls.

![KDE Notes & Chords mid-case: The Smudged Man](screenshot.png)

## Quick start (browser, any system)

You need Python 3.9 or newer and nothing else.

From the repository root:

```sh
python run-standalone.py
```

On Windows you can also double-click `run-browser.bat`. The launcher starts a small local server on `127.0.0.1:43140` and opens the game in your default browser. Use `--no-browser` to only serve, or `--port 43141` for another port. You can also run `python prod/kde_sys/server.py` directly and open `http://127.0.0.1:43140/` yourself.

Sound starts after your first click on **PLAY** (a browser rule).

## Deck Host window (optional)

On Windows, KDE Notes & Chords can also open in the Deck Host window from [ROM DECK](https://github.com/meandgrok/rom-deck-surface), the way it runs on the desk:

```bat
cd prod
run-kde.bat
```

`prod/run-in-deck-host.py` finds the Deck Host from the `KDE_DECK_HOST` environment variable (full path to `shell/deck_host.py`), from ROM DECK's `roms/` folder, or from a sibling `rom-deck-surface` folder. If no Deck Host is found it says so and points you to the browser launcher. Override the 800×600 window size with `KDE_WIDTH` and `KDE_HEIGHT`.

## Files

| Path | Role |
| --- | --- |
| `run-standalone.py` | Cross-platform browser launcher |
| `run-browser.bat` | Windows browser launcher |
| `prod/run-kde.bat` | Windows Deck Host launcher |
| `prod/run-in-deck-host.py` | Finds the Deck Host and opens the game in its window |
| `prod/rom.manifest` | Pocket ROM manifest (title, size, profile) |
| `prod/kde_sys/` | The game: `index.html`, `app.js`, `app.css`, local fonts, vendored Tone.js, and `server.py` |
| `tools/pack-itch.py` | Packs a one-folder itch drop (Deck Host + game) |
| `tools/fetch_fonts.py` | Re-downloads the latin font faces (only needed if fonts are missing) |

## Third-party

- Tone.js 15.1.22 — MIT
- Amatic SC, Permanent Marker, Special Elite — SIL OFL (Google Fonts)
- IBM Plex Mono — SIL OFL (IBM)

## Credits

Made by Dani and Grok in ALICE_BOX.

Repository: [meandgrok/kde-notes-chords-game](https://github.com/meandgrok/kde-notes-chords-game)
