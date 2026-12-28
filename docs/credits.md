# Credits and licenses

- License: [GPL-3.0](../LICENSE).
- Log patterns and raid state logic are ported from
  [TarkovMonitor](https://github.com/the-hideout/TarkovMonitor) (GPL-3.0).
- Maps: [tarkov.dev](https://tarkov.dev) and their authors, mainly Shebuka, under
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). They are loaded
  at run time; none are in this repository. Their license forbids commercial use and
  use in cheat software.
- Game data: the [tarkov.dev](https://tarkov.dev) API. `maps.json` is from the
  tarkov-dev project (MIT).
- Extracts that are open in some raids only: the chances are from the location data of the
  [SPT project](https://github.com/sp-tarkov/server-csharp), and the signs of an open extract
  (green flares) and the Lab gate rooms are from the Escape from Tarkov Wiki. They are written
  in `index.html`; the app loads neither source.
- Task progress, story chapters and chapter icons: [TarkovTracker.org](https://tarkovtracker.org).
  The icons are loaded from their site at run time; none are in this repository.
- Story guides: the [Escape from Tarkov Wiki](https://escapefromtarkov.fandom.com). The app
  links to it and reads only its section names.
- Ending routes: the [Story Endings flowchart](https://escapefromtarkov.fandom.com/wiki/Endings)
  by Callsign_Smokey (Kay08x), version 1.7.6. `story_routes.json` describes its routes in
  text; the image is not in this repository.
- Font of tabs and titles: [Chakra Petch](https://github.com/m4rc1e/Chakra-Petch), under the
  [SIL Open Font License](../licenses/ChakraPetch-OFL.txt). `index.html` contains its Latin letters.
- Map library: [Leaflet](https://leafletjs.com) (BSD 2-Clause), loaded from unpkg.com.
