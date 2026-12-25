# The server in Blood

`app` is the server of `raid_task_map.py`, written in Blood. It is one `.exe` that needs no Python and
serves the same page, `index.html`. The Python app stays the released app until the first release of the
`.exe`.

| File in `app` | Does | From |
|---|---|---|
| `run.blood` | Options, start, restart after an update | `raid_task_map.py` |
| `server.blood` | HTTP server, live events, access of other devices | `raid_task_map.py` |
| `api.blood` | Answers of `/api/...` | `raid_task_map.py` |
| `core.blood` | Shared state, changes of the task list, saving | `raid_task_map.py` |
| `config.blood` | `config.json` and `state.json` | `raid_task_map.py` |
| `watch.blood`, `logs.blood` | Screenshots and game logs | `raid_task_map.py`, `game_logs.py` |
| `tracker.blood` | TarkovTracker | `raid_task_map.py` |
| `crafts.blood`, `story.blood` | Crafts and story chapters | `crafts.py`, `story.py` |
| `update.blood` | Update from GitHub releases | `updater.py` |
| `windows.blood` | Windows functions: open a page, start a program | |

`mapview` and `mapview-ui` are a map viewer library for Blood. The server does not use them. The full
desktop app that used them is in the git history, up to commit `ed400e3`.

## Other devices

Settings → Other devices opens a second server for the home network, on the next port (3001). It is
off at first.

- A device needs the key from the Settings tab once. The browser then keeps it in a cookie. **New key**
  locks out all devices.
- The host in the address must be an IP address, so another site cannot reach the server through a name.
- A device can read everything the page shows and change tasks, steps and story marks. It cannot
  change settings, and it gets no folder paths and no part of a token.
- The connection is HTTP, not encrypted. Use it only in a network you trust.
- The first time, Windows asks about its firewall. Allow private networks.

The Python app does not have this part, so the page hides it there.

## Files

- `config.json`, `state.json` and `cache/` are in the folder of the `.exe`. The first two have the same
  format as in the Python app. `--dir FOLDER` uses another folder.
- Do not run both apps on the same files: each keeps the task list in memory and writes over the
  changes of the other.
- A `state.json` that cannot be read is never written over.
- Blood 0.0.22 cannot put a file into the program. `embed.py` turns `index.html`, `maps.json` and the
  story routes into `app/data.blood`, which git ignores. Run it before the first build and after each
  change of these files. `--page index.html` serves the file itself, for work on the page.

## Release

1. Set the new version in `app/update.blood` (`VERSION`) and `app/package.blood`.
2. Run `py -3 blood/release.py <output folder>`. It makes `raid-task-map.exe` and `NOTICES.txt` with
   the licenses of the Blood libraries.
3. Make a GitHub release with the tag `v` + version, both files, and the patch notes as its text.

At start (if Settings allow it) the program reads the GitHub releases, and the page asks before it
installs one. The program checks the size and the SHA-256 that GitHub shows for the file, gives the
running file the name `.exe.old`, and puts the new one in its place. A release with no SHA-256, a draft
and a pre-release are not offered. The next start removes the old file.

The updater of the Python app follows the branch `main` and does not look at these releases.

## Commands

Run these in the folder `blood`. Set `BLOOD_DB` to a folder outside Dropbox for the build store.

```
py -3 embed.py
blood pkg fetch
blood test app
blood build app --release -o raidmap.exe
raidmap --help
```

For tests, `--tracker http://127.0.0.1:PORT` and `--updates http://127.0.0.1:PORT/list` use stand-ins
for TarkovTracker and the GitHub releases. Use a test token and `--dir` with a test folder.
