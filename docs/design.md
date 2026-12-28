# Design System

The window (`blood/app`) and the page (`index.html`) use the same values. They are at the top of
`index.html` and in `blood/app/design.blood`. A test in `tests/e2e.test.js` compares the two files, and
fails when the page has a corner, a space or a text size that is not in the lists below.

The rules come from *The Design of Everyday Things*. The look comes from the menus of the game: dark
surfaces, small corners, thin edges and a light plate for the open tab.

## What each look means

| Look | Meaning | Examples |
|---|---|---|
| Raised surface with an edge | You can press it | Buttons, lists |
| Sunk surface | You can type in it or tick it | Text fields, checkboxes |
| Light plate, dark text | You are here | Open tab, trader, ending route, game mode |
| Yellow edge or yellow box | It is on | **Layers**, checkboxes |
| Yellow fill | The usual next step; one in a box | **Open the map**, **Update** |
| Red text and edge | It stops or removes something | **Close the app** |
| Flat tint, no edge | A state; you cannot press it | `available`, `locked`, `Optional` |

- A thing that you cannot press must not look like a button.
- One color has one meaning: green is good, yellow is on or yours, amber is a condition or a wait, red is
  an error or a risk.
- In a question, the safe answer has the yellow fill.
- Show all choices when there are two or three. Use a list for more.
- Text that belongs to a checkbox also works the checkbox.

Two controls copy the game and have their own colors: the hexagon buttons of the hideout stations and the
gold tiles of the story chapters.

## Space

| Name | Size | Use |
|---|---|---|
| `s0` | 2 px | Lines of one text |
| `s1` | 4 px | Inside small things; between rows of a list |
| `s2` | 8 px | Between controls; inside a control |
| `s3` | 12 px | Inside a box; from the edge of the page |
| `s4` | 16 px | Between columns and groups |
| `s5` | 24 px | One step to the right (a box of 16 and a gap of 8) |
| `s6` | 40 px | Below the end of a long page |

## Edges, corners and heights

- An edge is 1 px wide. A line of 2 px shows a state: the left side of a task, or the keyboard focus.
- `line` separates parts of one surface. `edge` goes around something you can use. `edge-hover` shows that the
  pointer is on it.
- Corners: 2 px (`r1`) for marks such as checkboxes and tags, 4 px (`r2`) for controls and boxes.
- Controls are 28 px high (`h`), and 20 px (`h-small`) inside a line of text. On a phone they are 36 and 28 px.
- A single button at the end of a text stays on one line with the last word. A group of buttons, or a count with
  buttons, can go to a new line.

## Text

| Name | Size | Use |
|---|---|---|
| `t1` | 11 px | Tags, small buttons, table heads |
| `t2` | 12 px | Notes and details; buttons in the window |
| `t3` | 13 px | Text and controls |
| `t4` | 15 px | Titles and large values |
| `t5` | 26 px | The name of the open chapter |

Tabs and titles use Chakra Petch SemiBold: square letters with cut corners, similar to the font of the game. All
other text uses the font of the system.

The font is inside `index.html`, so all devices show it and no other site is asked for it. The window takes it from
there and saves it as `cache/titles.ttf`. It has only Latin letters; `pyftsubset` of fontTools made it from the file in
the [Google Fonts repository](https://github.com/google/fonts/tree/main/ofl/chakrapetch).

## Icons

- The page has one set, drawn with lines of one width on 16 x 16. It is at the start of the body of `index.html`.
  `ico("wiki")` gives an icon as HTML.
- Do not use text characters or emoji as icons. They look different on each device.
- An icon has the color of its text. The key is orange, as on the map.
- A button with only an icon has a `title`.
- The icon of the app is the task marker of the map, with wider lines. It is in `<link rel="icon">` of `index.html`
  and again in `KEY_PAGE` of `server.blood`. `blood/icon.py` draws it for the program from the one in `index.html`.
- An arrow before a name shows that a click opens or closes the steps.
