# Port to Blood

The Python app stays the released app until every part below is done. Order of work:

| # | Part | From | Status |
|---|---|---|---|
| 1 | Map viewer library | Leaflet | Done: `mapview`, `mapview-ui` |
| 2 | Map window: 13 maps, floors, satellite, extracts | `index.html` | Done |
| 3 | Config and state files, one per game mode | `raid_task_map.py` | |
| 4 | Screenshot position, arrow and trail | `raid_task_map.py`, `index.html` | |
| 5 | Game logs: tasks, raid, transits, raid timer | `game_logs.py` | |
| 6 | Tasks tab | `index.html` | |
| 7 | Task markers and zones, task items, locks, battle pass documents, chance of an extract | `index.html` | |
| 8 | TarkovTracker: read, write queue | `raid_task_map.py` | |
| 9 | Crafts tab | `crafts.py`, `index.html` | |
| 10 | Story tab, wiki guides | `story.py`, `index.html` | |
| 11 | Settings tab and status | `index.html` | |
| 12 | Updater for one `.exe` | `updater.py` | |

Parts 4 and 5 can be checked against the Python tests: port each test with its code.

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
```

Run `blood pkg fetch` once on each PC, before the first build.

`--shot` draws one frame without a window: file, map, floor, `svg` or `photo`, zoom levels.
Blood keeps its build store in `.blood/` here. Set `BLOOD_DB` to a folder outside Dropbox.
