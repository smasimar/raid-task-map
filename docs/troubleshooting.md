# Troubleshooting

| Problem | Fix |
| --- | --- |
| "Could not start on port 3000" | Another program uses the port. Run `raid-task-map.exe --port 3005` in a terminal. |
| A phone or laptop cannot open the address | Check that the device is in the same network and that Windows Firewall allows `raid-task-map.exe` in private networks. If the app window shows more than one address, try the others. |
| The marker does not move | Check that the app window finds the screenshots folder (usually `Documents\Escape From Tarkov\Screenshots`) and that the Map tab shows your map. |
| The map does not change when a raid loads | Check that the app window finds the logs folder and that "Select the map when a raid loads" is ticked. |
| "Read past logs" proposes completed tasks | The game deletes old logs. Tasks that TarkovTracker shows as completed are left out; untick the others. |
| "TarkovTracker daily write limit reached" | A free account can send 100 changes a day. The app sends the rest after 00:00 UTC. |
| "TarkovTracker answered 401" | The token is wrong, revoked or for the other game mode. |
| The Crafts tab shows "?" for a profit | The craft uses or makes an item with no price, such as a task item. The app cannot calculate that profit. |
| The Flea prices row shows "Old" | tarkov.dev did not answer. The app uses the saved prices. Click **Download now** again after some minutes. |
| The Story tab cannot load the chapters | TarkovTracker.org did not answer. In the app window, open **Status** and click **Download now** in the Story chapters row after some minutes. |
| A step's **↗** opens the wrong wiki section | The app finds a section by its words, and some wiki headings use other words. Use the **↗** next to the chapter name. |
