# Privacy

- By default the app listens only on `127.0.0.1` and refuses requests from other sites. If you turn on
  **Other devices**, it also listens in your home network, and each device needs the key. Only the page with the map (`/mini`) needs no key: it shows your
  position and task locations to any device in that network.
- Tokens are in `config.json` in plain text. Do not share it. Git ignores it.
- Ticked tasks, story marks and unsent changes are in `state.json`.
- The app contacts only `tarkov.dev`, `unpkg.com` (Leaflet), `api.tarkovtracker.org`
  (with your token), `tarkovtracker.org` (story chapters and icons, no token),
  `escapefromtarkov.fandom.com` (wiki section names, no token) and `github.com` (update
  check; you can turn it off).
- Screenshots are deleted only if you tick **Delete each screenshot after reading its
  position** (off by default).
