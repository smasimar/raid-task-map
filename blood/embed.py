"""Puts the page and the data files into app/data.blood, so that the program is one file.

    py -3 blood/embed.py

Blood 0.0.22 cannot take a file into a program by itself. release.py runs this; run it by hand
before `blood build` or `blood test`. Git ignores the output.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE.parent
OUT = HERE / "app" / "data.blood"


def raw(text: str) -> str:
    assert '"##' not in text and "\r" not in text, "the text has the end mark of a raw text"
    return f'r##"{text}"##'


def compact(obj) -> str:
    return raw(json.dumps(obj, ensure_ascii=False, separators=(",", ":")))


def routes() -> dict:
    """The ending routes of The Ticket, made ready for the page. Each step that can be marked gets
    "mark": the id that its done or failed mark uses, which is the TarkovTracker step id for a step
    with "ref"."""
    data = json.loads((APP / "story_routes.json").read_text(encoding="utf-8"))
    steps = [st for sec in data["sections"].values() for st in sec["steps"]]
    for st in steps:
        if st.get("escape"):
            st["text"] = data["escapeText"]
        if st.get("kind") != "note":
            st["mark"] = st.get("ref") or st["id"]
        assert st["text"], f"a step has no text: {st}"
    ids = [st["id"] for st in steps if "id" in st]
    assert len(ids) == len(set(ids)), "two steps have the same id"
    for r in data["routes"]:
        assert all(s in data["sections"] for s in r["sections"]), f"route {r['id']} has an unknown section"
    return data


def source() -> str:
    page = (APP / "index.html").read_text(encoding="utf-8")
    maps = json.loads((APP / "maps.json").read_text(encoding="utf-8"))
    return f'''/// The page and the data files. Made by embed.py: do not change this file by hand.
namespace raidmap

/// index.html
pub const DATA_PAGE: str = {raw(page)}

/// maps.json
pub const DATA_MAPS: str = {compact(maps)}

/// The ending routes of story_routes.json, in the form of `/api/story`.
pub const DATA_ROUTES: str = {compact(routes())}
'''


if __name__ == "__main__":
    new = source()
    OUT.write_text(new, encoding="utf-8", newline="\n")
    print(f"wrote {OUT.name}, {len(new)} characters")
