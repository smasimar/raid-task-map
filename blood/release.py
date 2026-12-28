"""Makes the files for a release: raid-task-map.exe and NOTICES.txt.

    py -3 blood/release.py <output folder>

1. Puts the present page (index.html), maps.json and story routes into app/data.blood.
2. Gets the packages and builds the program with "blood build app --release", in a new store.
3. Marks it as a window program, so that Windows opens no console with it. Blood 0.0.22 has no
   setting for this: it is one number in the header of the file.
4. Puts the icon into it (icon.py).
5. Joins the licenses of Blood, its libraries and the title font, which are part of the program, in
   NOTICES.txt.

The version is VERSION in app/update.blood. Make a GitHub release with the tag "v" + VERSION and
both files, with their names. The program finds the release and checks the file with the SHA-256 that
GitHub shows for it.
"""
import hashlib
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import embed
import icon

HERE = Path(__file__).resolve().parent
NAME = "raid-task-map.exe"


def no_console(data: bytearray) -> bytearray:
    """Sets the subsystem of a 64-bit Windows program to 2 (window)."""
    head = struct.unpack_from("<I", data, 60)[0]
    assert data[:2] == b"MZ" and data[head:head + 4] == b"PE\0\0", "not a Windows program"
    at = head + 24 + 68
    assert struct.unpack_from("<H", data, at)[0] in (2, 3), "unknown kind of program"
    struct.pack_into("<H", data, at, 2)
    return data


def notices() -> str:
    """The licenses that come with the Blood compiler."""
    home = Path(shutil.which("blood")).resolve().parent.parent
    parts = ["Raid Task Map is free software under the GNU General Public License, version 3.\n"
             "Source code: https://github.com/smasimar/raid-task-map\n\n"
             "The program contains parts of Blood and its libraries, with the licenses below.\n"]
    for name in ("LICENSE", "THIRD-PARTY-NOTICES.md", "UNICODE-LICENSE.txt"):
        parts.append(f"{'=' * 78}\n{name}\n{'=' * 78}\n\n" + (home / name).read_text(encoding="utf-8"))
    parts.append(f"{'=' * 78}\nChakra Petch, the font of tabs and titles\n{'=' * 78}\n\n" + (HERE.parent / "licenses" / "ChakraPetch-OFL.txt").read_text(encoding="utf-8"))
    return "\n".join(parts)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).resolve()
    embed.OUT.write_text(embed.source(), encoding="utf-8", newline="\n")
    version = re.search(r'VERSION: str = "([^"]+)"', (HERE / "app" / "update.blood").read_text(encoding="utf-8")).group(1)
    package = re.search(r'version: "([^"]+)"', (HERE / "app" / "package.blood").read_text(encoding="utf-8")).group(1)
    if version != package:
        sys.exit(f"app/update.blood has version {version}, app/package.blood has {package}")
    blood = shutil.which("blood")
    if not blood:
        sys.exit("The Blood compiler is not in PATH")
    out.mkdir(parents=True, exist_ok=True)
    exe = out / NAME
    # a new store each time: a damaged or old one cannot change the release
    with tempfile.TemporaryDirectory(prefix="raid-task-map-", ignore_cleanup_errors=True) as store:
        env = {**os.environ, "BLOOD_DB": Path(store).as_posix()}
        for args in (["pkg", "fetch"], ["build", "app", "--release", "-o", exe.as_posix()]):
            if subprocess.run([blood, *args], cwd=HERE, env=env).returncode != 0:
                sys.exit(f"blood {args[0]} failed: no release was made")
    exe.write_bytes(no_console(bytearray(exe.read_bytes())))
    icon.add_icon(exe)
    data = exe.read_bytes()
    (out / "NOTICES.txt").write_text(notices(), encoding="utf-8")
    print(f"{exe}\nversion {version}, {len(data)} bytes\nsha256 {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
