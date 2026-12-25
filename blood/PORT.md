# Port to Blood

Every part below is done. The Python app stays the released app until the first release of the `.exe`.

| # | Part | From | Status |
|---|---|---|---|
| 1 | Map viewer library | Leaflet | Done: `mapview`, `mapview-ui` |
| 2 | Map window: 13 maps, floors, satellite, extracts | `index.html` | Done |
| 3 | Config and state files, one per game mode | `raid_task_map.py` | Done |
| 4 | Screenshot position, arrow and trail | `raid_task_map.py`, `index.html` | Done |
| 5 | Game logs: tasks, raid, transits, raid timer | `game_logs.py` | Done |
| 6 | Tasks tab | `index.html` | Done |
| 7 | Task markers and zones, task items, locks, battle pass documents, chance of an extract, mission cards, mini view | `index.html` | Done |
| 8 | TarkovTracker: read, write queue | `raid_task_map.py`, `index.html` | Done |
| 9 | Crafts tab | `crafts.py`, `index.html` | Done |
| 10 | Story tab, wiki guides | `story.py`, `index.html` | Done |
| 11 | Settings tab and status | `index.html` | Done |
| 12 | Updater for one `.exe` | `updater.py` | Done |

The Python tests of a part are ported with its code.

## Files

- `config.json` and `state.json` have the same format as in the Python app. The program reads
  and writes them in the folder of the `.exe`, from wherever it starts. `--dir FOLDER` uses another
  folder.
- Do not use the Python app at the same time: it keeps the task list in memory, and its next change
  writes over the changes of this program.
- A `state.json` that cannot be read is never written over.
- `%LOCALAPPDATA%/raid-task-map/view.json` keeps the open map, the switches, the trail and the settings
  of the Tasks tab.

A new trail starts with a new raid, by the start time of its first map: local raids have no raid id.

## Open points

- Blood 0.0.22 cannot put a file into the program. `embed.py` turns `maps.json` and
  `story_routes.json` into `app/data.blood`. Run it after each change of the two files.
- Blood 0.0.22 cannot make a program without a console window. `release.py` changes that number in
  the finished file.
- `ui.desktop` of Blood 0.0.22 does not build with MSVC, so web pages open through `ShellExecuteW`.
- `ui` of Blood 0.0.22 cannot turn text, so street names are always horizontal.
- Dashed lines in the SVG maps (railroads, power lines) draw solid.

## Release

1. Set the new version in `app/update.blood` (`VERSION`) and `app/package.blood`.
2. Run `py -3 blood/release.py <output folder>`. It makes `raid-task-map.exe` and `NOTICES.txt` with
   the licenses of the Blood libraries.
3. Make a GitHub release with the tag `v` + version, both files, and the patch notes as its text.

At start (if Settings allow it) the program reads the GitHub releases and asks before it installs
one. It checks the size and the SHA-256 that GitHub shows for the file, gives the running file the
name `.exe.old`, and puts the new one in its place. A release with no SHA-256, a draft and a
pre-release are not offered. The next start removes the old file.

The updater of the Python app follows the branch `main` and knows nothing of these releases.

## Commands

```
blood pkg fetch
blood test mapview
blood test app
blood build app --release -o raidmap.exe
raidmap --shot out.png customs "2nd Floor" svg 2
raidmap --shot out.png tasks Prapor "By map"
raidmap --raids <session folder>...
raidmap --past <Logs folder>
raidmap --tasks <folder>
raidmap --marks <folder>
raidmap --shot out.png crafts Profit "text to search"
raidmap --crafts pve
raidmap --shot out.png story the-ticket "" survivor
raidmap --story pve
raidmap --shot out.png settings 900
raidmap --update
py -3 embed.py
py -3 embed.py --check
```

Run `blood pkg fetch` once on each PC, before the first build.

`--shot` draws one frame without a window: file, map, floor, `svg` or `photo`, zoom levels.
Names of screenshots after that show the arrow and the trail; `+locks`, `+docs`, `+down`, `+off`,
`+mini`, `+exits` and `"+hover TEXT"` change the view. `--raids` prints the raid states and task
messages of game log folders, or of the newest session. `--past` prints what all old logs say in the
end about each task. `--tasks` prints the task list for saved files of tarkov.dev, with every order, to
compare it with the page. `--marks` does the same for the marks and mission cards of each map.

`--tracker http://127.0.0.1:PORT` uses a stand-in for TarkovTracker on this computer. Use it for tests,
with a test token.

`--update` looks for a new version and installs it, without a window. `--updates
http://127.0.0.1:PORT/list` uses a stand-in for the GitHub list, also for the window and for
`--shot`. `--no-update` starts without the search.

`--crafts` prints the cost and profit of each craft of a game mode, twice: with the 24-hour average
and trader prices, and with the lowest offers and no traders.

`--story` prints the chapters and steps with some sample marks.

Game data from tarkov.dev is loaded again after 6 hours, prices after 8 hours, story chapters
after 24 hours. An unknown option is an error, so a typing error does not open the window. Map pictures are kept.
Blood keeps its build store in `.blood/` here. Set `BLOOD_DB` to a folder outside Dropbox.
