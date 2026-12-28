# Raid Task Map

A companion app for Escape from Tarkov on Windows. It shows your tasks, their locations, the
extracts and your position on a map.

[![Map tab on Shoreline, Map tab on Streets of Tarkov, and Tasks tab](docs/screenshots/overview.webp)](docs/screenshots)

Full size: [Shoreline](docs/screenshots/map-shoreline.webp) ·
[Streets of Tarkov](docs/screenshots/map-streets.webp) · [Tasks tab](docs/screenshots/tasks.webp)

- Task locations, extracts and floors for each map
- Your position on the map when you take a screenshot in a raid
- Follows the game logs: selects the map, and ticks the tasks you accept
- Reads and sends task progress with [TarkovTracker.org](https://tarkovtracker.org) (optional)
- Craft profits, and the steps of the story chapters
- Can show the map on a phone or laptop in your home network

The app reads only the game's log files and the file names of your screenshots, and looks in the
Windows list of programs to see if the game runs. It does not read game memory or network traffic,
and it does not change game files. The game's license agreement does not permit such tools. **Use the
app at your own risk.**

## Setup

1. Put `raid-task-map.exe` from the
   [latest release](https://github.com/smasimar/raid-task-map/releases/latest) in its own folder and
   start it.
   - The file is not signed: if Windows stops it, click **More info** → **Run anyway**.
2. In the game (Settings → Controls), bind a key to **Screenshot**.
3. On the Tasks tab, tick your tasks, or click **Read past logs** to find them.
4. Optional: create an API token on tarkovtracker.org (Settings → API Tokens) and paste it on the
   **Settings** tab of the app window.

<img src="docs/screenshots/app-window.webp" width="520" alt="The app window: connections and activity on the Status tab">

## More

- [User Guide](docs/guide.md): map markers, phone or laptop, crafts, story
- [Troubleshooting](docs/troubleshooting.md): common problems and how to fix them
- [Privacy](docs/privacy.md): what the app saves and which sites it contacts
- [Development](blood/README.md): build and test
- [Credits and licenses](docs/credits.md)

License: [GPL-3.0](LICENSE). Maps and game data are from [tarkov.dev](https://tarkov.dev). This project
is not affiliated with or approved by Battlestate Games. Escape from Tarkov is a trademark of
Battlestate Games Limited.
