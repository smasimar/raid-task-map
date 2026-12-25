"""Puts the page and the data files into app/data.blood, so that the program is one file.

    py -3 blood/embed.py

Blood 0.0.22 cannot take a file into a program by itself. release.py runs this; run it by hand
before `blood build` or `blood test`. Git ignores the output.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE.parent
OUT = HERE / "app" / "data.blood"
sys.path.insert(0, str(APP))
import story  # noqa: E402


def raw(text: str) -> str:
    assert '"##' not in text and "\r" not in text, "the text has the end mark of a raw text"
    return f'r##"{text}"##'


def compact(obj) -> str:
    return raw(json.dumps(obj, ensure_ascii=False, separators=(",", ":")))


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
pub const DATA_ROUTES: str = {compact(story.routes())}
'''


if __name__ == "__main__":
    new = source()
    OUT.write_text(new, encoding="utf-8", newline="\n")
    print(f"wrote {OUT.name}, {len(new)} characters")
