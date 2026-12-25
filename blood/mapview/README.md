# mapview

A pan-and-zoom map viewer for [Blood](https://github.com/anomalyco/blood), in two packages:

- `mapview`: coordinates, camera, SVG layers, tile layers and pointer input. It turns a view into
  one RGBA picture. It opens no window, file or connection, so all of it runs in tests.
- `mapview.ui` (in `../mapview-ui`): shows that picture as a `ui` node and puts your own nodes at
  map points.

Tested with Blood 0.0.22 on Windows.

## Use

```blood
let world = mapview.Projection.new(0.239, 168.65, 0.239, 136.35, 180.0)
let area = world.area(mapview.Pt.new(698.0, -307.0), mapview.Pt.new(-372.0, 237.0))
let cam = mapview.Camera.fit(area, 1060.0, 800.0, 7.0)

let doc = mapview.Vector.parse(svg_text, ["Ground_Level"])?   // show only this group
let pic = mapview.Picture.new()
pic.begin(1060, 800, 1.0, svg.rgba(16, 18, 20, 255))?
pic.draw_vector(cam, doc, area)
```

In a window, `mapview.ui.Screen.upload` sends the picture, `mapview.ui.surface` shows it, and
`mapview.Hand.apply` moves the camera with the pointer events that `surface` sends:

```blood
mapview.ui.surface(mut v, "map", s.cam, s.screen, { t => .Some(Msg.Touch(t)) }) { mut v =>
    mapview.ui.pin(mut v, "home", s.cam, world.to_flat(place), 0.0, 0.0) { mut v => v.label("Home") }
}
```

`Picture.draw_over` draws SVG elements in screen points over the layers: use it for many marks. `send`
also gets moves with no button down, so it can return a message when the pointer comes to a mark, and
`.None` for all other moves.

For tiles, `TileSet.needed` lists the tiles of a view, middle first. Load them as you like, put them
in a `TileCache` and call `Picture.draw_tiles`. A coarser tile fills the place of one that is not
ready.

## Limits

- SVG `<style>` rules work only for plain class selectors (`.water { … }`). Dashed lines draw solid.
- There is no animation between two views.
- Each new view draws and uploads the whole picture. For a 2120 x 1600 picture on the author's PC,
  an SVG map takes about 14 ms and a tile map about 21 to 28 ms.

License: GPL-3.0, as the rest of this repository.
