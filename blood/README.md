# The app

`app` is Raid Task Map: a window with the settings and a server for the page, written in Blood. The build makes one `.exe` that also contains
the page, `index.html`.

| File in `app` | Does |
|---|---|
| `run.blood` | Options, start, restart after an update |
| `window.blood`, `panel.blood` | The window: what it shows, and what a click changes |
| `design.blood` | Colors, space and controls of the window: [Design System](../docs/design.md) |
| `win/text.c` | Sharper small text in the window (whole pixels) |
| `settings.blood` | Saves the settings; downloads that the window starts |
| `server.blood` | HTTP server, live events, access of other devices |
| `api.blood` | Answers of `/api/...` |
| `core.blood` | Shared state, changes of the task list, saving |
| `config.blood` | `config.json` and `state.json` |
| `watch.blood`, `shots.blood`, `logs.blood` | Screenshots and game logs |
| `tracker.blood` | TarkovTracker |
| `crafts.blood`, `story.blood` | Crafts and story chapters |
| `update.blood` | Update from GitHub releases |
| `windows.blood` | Windows functions: open a page, start a program |
| `json.blood` | Help functions for JSON |

Other files in the repository:

| File | Purpose |
|---|---|
| `index.html` | The page: map, task lists, crafts, story |
| `maps.json` | Map projection settings, from tarkov.dev |
| `story_routes.json` | The four ending routes of The Ticket, written by hand from the Story Endings flowchart |
| `tests` | Tests of the page; `tests/fixtures` has log lines from a real game session, IDs and addresses masked |

Two earlier versions are in the git history: the Python server (last in the tag `v0.1.0`) and a full
desktop app with a map viewer library for Blood (commit `ed400e3`).

## Other devices

**Other devices** in the window opens a second server for the home network, on the next port (3001). It is
off at first.

- A device needs the key from the window once. The browser then keeps it in a cookie. **New key**
  locks out all devices.
- `/mini` needs no key. That page reads only from `/mini/...`: map, raid, position, ticked tasks and
  progress, without names, file names or notes. It cannot change anything.
- The host in the address must be an IP address, so another site cannot reach the server through a name.
- A device can read everything the page shows and change tasks, steps and story marks. It cannot
  change settings, and it gets no folder paths and no part of a token.
- The connection is HTTP, not encrypted. Use it only in a network you trust.
- The first time, Windows asks about its firewall. Allow private networks.

## Files

- `config.json`, `state.json` and `cache/` are in the folder of the `.exe`. `--dir FOLDER`
  uses another folder.
- Do not run two copies on the same files: each keeps the task list in memory and writes over the
  changes of the other.
- A `state.json` that cannot be read is never written over.
- Blood 0.0.22 cannot put a file into the program. `embed.py` turns `index.html`, `maps.json` and the
  story routes into `app/data.blood`, which git ignores. Run it before the first build and after each
  change of these files. `--page index.html` serves the file itself, for work on the page.

## Release

1. Set the new version in `app/update.blood` (`VERSION`) and `app/package.blood`.
2. Run `py -3 blood/release.py <output folder>`. It makes `raid-task-map.exe` and `NOTICES.txt` with
   the licenses of the Blood libraries.
   It also puts the icon into the file (`icon.py`), and marks it as a window program: without that, Windows
   opens a console with it.
3. Make a GitHub release with the tag `v` + version, both files, and the patch notes as its text.

At start (if the settings allow it) the program reads the GitHub releases, and the page and the window
ask before they install one. The program checks the size and the SHA-256 that GitHub shows for the file, gives the
running file the name `.exe.old`, and puts the new one in its place. A release with no SHA-256, a draft
and a pre-release are not offered. The next start removes the old file.

## Commands

Run these in the folder `blood`.

```
py -3 embed.py
blood pkg fetch
blood test app
blood build app --release -o raidmap.exe
raidmap --help
```

`--no-window` runs only the server, and `--no-browser` does not open the page.

The page has its own tests (Node.js and jsdom). Run them in the main folder:

```
cd tests; npm install; npm test
```

For tests, `--tracker http://127.0.0.1:PORT` and `--updates http://127.0.0.1:PORT/list` use stand-ins
for TarkovTracker and the GitHub releases. Use a test token and `--dir` with a test folder.
