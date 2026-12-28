"""Puts the icon of the page into the program. release.py uses this.

The icon is the task marker of the map: diamonds, one in the other. index.html has it as a small SVG
in <link rel="icon">, and this file draws the same diamonds in the sizes that Windows uses. Blood 0.0.22
has no setting for an icon, so Windows itself writes it into the finished file.
"""
import ctypes
import re
import struct
import zlib
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "index.html"
SIZES = (16, 20, 24, 32, 40, 48, 64, 256)
ICON, GROUP_ICON, ENGLISH = 3, 14, 0x409


def diamonds() -> list:
    """From the outer one to the inner one: half of its width, in a square of 32, and its color."""
    link = re.search(r'<link rel="icon"[^>]*>', PAGE.read_text(encoding="utf-8")).group(0)
    found = re.findall(r"d='M16 (\d+)L[^']*' fill='%23(\w{6})'", link)
    assert len(found) == 3, "the icon of the page is not three diamonds"
    return [(16 - int(top), bytes.fromhex(color)) for top, color in found]


def png(size: int, shapes: list) -> bytes:
    rows = bytearray()
    for y in range(size):
        rows.append(0)
        for x in range(size):
            away = abs(x + 0.5 - size / 2) + abs(y + 0.5 - size / 2)
            color, alpha = (0.0, 0.0, 0.0), 0.0
            for half, paint in shapes:
                # how much of the pixel is inside, from its distance to the edge
                part = min(1.0, max(0.0, (half * size / 32 - away) / 2 ** 0.5 + 0.5))
                total = part + alpha * (1 - part)
                if total:
                    color = tuple((p * part + c * alpha * (1 - part)) / total for p, c in zip(paint, color))
                alpha = total
            rows += bytes(round(v) for v in (*color, alpha * 255))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))


def add_icon(exe: Path) -> None:
    """The icon group gets the number 1: app/windows.blood asks for it."""
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.BeginUpdateResourceW.restype = ctypes.c_void_p
    k.BeginUpdateResourceW.argtypes = [ctypes.c_wchar_p, ctypes.c_int]
    k.UpdateResourceW.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_ushort, ctypes.c_char_p, ctypes.c_uint]
    k.EndUpdateResourceW.argtypes = [ctypes.c_void_p, ctypes.c_int]
    shapes = diamonds()
    images = [png(size, shapes) for size in SIZES]
    group = struct.pack("<HHH", 0, 1, len(SIZES))
    for i, (size, image) in enumerate(zip(SIZES, images), 1):
        group += struct.pack("<BBBBHHIH", size % 256, size % 256, 0, 0, 1, 32, len(image), i)
    parts = [(ICON, i, image) for i, image in enumerate(images, 1)] + [(GROUP_ICON, 1, group)]
    job = k.BeginUpdateResourceW(str(exe), 0)
    done = job and all(k.UpdateResourceW(job, kind, i, ENGLISH, data, len(data)) for kind, i, data in parts)
    if not done or not k.EndUpdateResourceW(job, 0):
        raise ctypes.WinError(ctypes.get_last_error())
