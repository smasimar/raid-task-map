# Port to Blood

The Python app stays the released app until every part below is done. Order of work:

| # | Part | From | Status |
|---|---|---|---|
| 1 | Map viewer library | Leaflet | Done: `mapview`, `mapview-ui` |
| 2 | Map window: 13 maps, floors, satellite, extracts | `index.html` | Done |
| 3 | Config and state files, one per game mode | `raid_task_map.py` | Done; the window only reads `config.json`, and nothing writes `state.json` yet |
| 4 | Screenshot position, arrow and trail | `raid_task_map.py`, `index.html` | Done |
| 5 | Game logs: tasks, raid, transits, raid timer | `game_logs.py` | Done; task messages are read, and go into the task list with part 6 |
| 6 | Tasks tab | `index.html` | |
| 7 | Task markers and zones, task items, locks, battle pass documents, chance of an extract | `index.html` | |
| 8 | TarkovTracker: read, write queue | `raid_task_map.py` | |
| 9 | Crafts tab | `crafts.py`, `index.html` | |
| 10 | Story tab, wiki guides | `story.py`, `index.html` | |
| 11 | Settings tab and status | `index.html` | |
| 12 | Updater for one `.exe` | `updater.py` | |

The Python tests of a part are ported with its code.

## Files

- `config.json` and `state.json` have the same format as in the Python app. The program reads
  `config.json` from the current folder.
- `%LOCALAPPDATA%/raid-task-map/view.json` keeps the open map, the switches and the trail.

A new trail starts with a new raid, by the start time of its first map. The Python app uses the raid
id, which local raids do not have.

## Open points

- `maps.json` is read from the current folder. Blood cannot put a file into the program, so the
  release needs the file beside the `.exe`, or a step that turns it into Blood source.
- Files from tarkov.dev are kept forever. They need an age limit, as `cache/` has now.
- Dashed lines in the SVG maps (railroads, power lines) draw solid.

## Commands

```
blood pkg fetch
blood test mapview
blood test app
blood build app --release -o raidmap.exe
raidmap --shot out.png customs "2nd Floor" svg 2
raidmap --raids <session folder>...
```

Run `blood pkg fetch` once on each PC, before the first build.

`--shot` draws one frame without a window: file, map, floor, `svg` or `photo`, zoom levels.
Names of screenshots after that show the arrow and the trail. `--raids` prints the raid states and task
messages of game log folders, or of the newest session.
Blood keeps its build store in `.blood/` here. Set `BLOOD_DB` to a folder outside Dropbox.
