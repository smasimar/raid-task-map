"""Puts maps.json and story_routes.json into app/data.blood, so that the program is one file.

    py -3 blood/embed.py           write app/data.blood
    py -3 blood/embed.py --check   exit code 1 when app/data.blood is old

Blood 0.0.22 cannot take a file into a program by itself. Run this after each change of the two
JSON files.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "app" / "data.blood"


def text_of(name: str) -> str:
    data = json.loads((HERE.parent / name).read_text(encoding="utf-8"))
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    assert '"#' not in text, f"{name} has the end mark of a raw text"
    return text


def source() -> str:
    return f'''/// The data files of the program. Made by embed.py: do not change this file by hand.
namespace raidmap

/// maps.json
pub const DATA_MAPS: str = r#"{text_of("maps.json")}"#

/// story_routes.json
pub const DATA_ROUTES: str = r#"{text_of("story_routes.json")}"#
'''


if __name__ == "__main__":
    new = source()
    if "--check" in sys.argv:
        old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if old != new:
            print("app/data.blood is old: run  py -3 blood/embed.py")
            sys.exit(1)
        print("app/data.blood is up to date")
    else:
        OUT.write_text(new, encoding="utf-8", newline="\n")
        print(f"wrote {OUT.name}, {len(new)} characters")
