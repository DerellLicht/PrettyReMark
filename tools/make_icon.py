# Claude: builds assets/favicon.ico (multi-size) from assets/logo_square.jpg.
# Usage (from the repo root):  python tools/make_icon.py
# Needs Pillow.  The source art has a white background, so the background is
# made transparent first (flood fill from the corners), then every size is
# scaled down from the full-size art.  Sizes up to 48 are stored as BMP
# (most compatible); 64 and up are stored as PNG, as Windows expects.
import io
import struct
from collections import deque
from pathlib import Path

from PIL import Image, ImageFilter

SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "logo_square.jpg"
DST = ROOT / "assets" / "favicon.ico"


def make_transparent(img):
    # Claude: pixels that are near-white AND connected to the image border become
    # transparent; white inside the artwork is kept.  The mask edge is softened
    # slightly so the shape does not get a jagged outline.
    img = img.convert("RGB")
    w, h = img.size
    px = img.load()
    seen = bytearray(w * h)
    queue = deque()
    for x in range(w):
        queue.append((x, 0))
        queue.append((x, h - 1))
    for y in range(h):
        queue.append((0, y))
        queue.append((w - 1, y))
    while queue:
        x, y = queue.popleft()
        if x < 0 or y < 0 or x >= w or y >= h or seen[y * w + x]:
            continue
        r, g, b = px[x, y]
        if min(r, g, b) < 215:
            continue
        seen[y * w + x] = 1
        queue.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    mask = Image.new("L", (w, h), 255)
    mp = mask.load()
    for y in range(h):
        row = y * w
        for x in range(w):
            if seen[row + x]:
                mp[x, y] = 0
    mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def bmp_entry(img):
    # Claude: ICO BMP entry = DIB header (height doubled) + bottom-up BGRA pixels
    # + a 1-bit AND mask (all zero, because the alpha channel does the work).
    w, h = img.size
    header = struct.pack("<IiiHHIIiiII", 40, w, h * 2, 1, 32, 0, 0, 0, 0, 0, 0)
    px = img.load()
    rows = []
    for y in range(h - 1, -1, -1):
        row = bytearray()
        for x in range(w):
            r, g, b, a = px[x, y]
            row += bytes((b, g, r, a))
        rows.append(bytes(row))
    stride = ((w + 31) // 32) * 4
    return header + b"".join(rows) + bytes(stride * h)


def png_entry(img):
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


def main():
    art = make_transparent(Image.open(SRC))
    entries = []
    for size in SIZES:
        scaled = art.resize((size, size), Image.LANCZOS)
        data = png_entry(scaled) if size >= 64 else bmp_entry(scaled)
        entries.append((size, data))
    out = bytearray(struct.pack("<HHH", 0, 1, len(entries)))
    offset = 6 + 16 * len(entries)
    for size, data in entries:
        dim = 0 if size >= 256 else size
        out += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    for _, data in entries:
        out += data
    DST.write_bytes(out)
    print("wrote", DST, len(out), "bytes,", len(entries), "sizes")


main()
