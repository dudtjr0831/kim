#!/usr/bin/env python3
"""Save a Flow image from an `opencli browser eval` data URL, or report an image's pixel size.

Usage:
  python3 save_image.py --from-eval eval.json --out flow-images/name.png
  python3 save_image.py --size flow-images/name.png

Standard library only. Prints one JSON object.
"""
import argparse
import base64
import json
import os
import re
import struct
import sys

EXT = {"png": ".png", "jpeg": ".jpg", "webp": ".webp", "gif": ".gif"}


def sniff(data):
    """Return (format, width, height) from the file header, or (None, None, None)."""
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return "png", w, h
    if data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 10:
        w, h = struct.unpack("<HH", data[6:10])
        return "gif", w, h
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP" and len(data) >= 30:
        chunk = data[12:16]
        if chunk == b"VP8X":
            w = int.from_bytes(data[24:27], "little") + 1
            h = int.from_bytes(data[27:30], "little") + 1
            return "webp", w, h
        if chunk == b"VP8 " and len(data) >= 30:
            w, h = struct.unpack("<HH", data[26:30])
            return "webp", w & 0x3FFF, h & 0x3FFF
        if chunk == b"VP8L" and len(data) >= 25:
            b = data[21:25]
            w = 1 + (((b[1] & 0x3F) << 8) | b[0])
            h = 1 + (((b[3] & 0x0F) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
            return "webp", w, h
        return "webp", None, None
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            seg = struct.unpack(">H", data[i + 2:i + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return "jpeg", w, h
            i += 2 + seg
        return "jpeg", None, None
    return None, None, None


def find_data_url(obj):
    """Find the first data: URL string anywhere in the eval output."""
    if isinstance(obj, str):
        m = re.search(r"data:[\w/+.-]+;base64,[A-Za-z0-9+/=\s]+", obj)
        return m.group(0) if m else None
    if isinstance(obj, dict):
        for v in obj.values():
            r = find_data_url(v)
            if r:
                return r
    if isinstance(obj, list):
        for v in obj:
            r = find_data_url(v)
            if r:
                return r
    return None


def fail(msg):
    print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False))
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--from-eval", help="file holding opencli eval output (JSON or a bare data URL)")
    g.add_argument("--size", help="image file to measure")
    ap.add_argument("--out", help="where to save (with --from-eval); extension is fixed to the real format")
    a = ap.parse_args()

    if a.size:
        with open(a.size, "rb") as f:
            data = f.read()
        fmt, w, h = sniff(data)
        if not fmt:
            fail("not a PNG/JPEG/WebP/GIF image: %s" % a.size)
        print(json.dumps({"ok": True, "path": a.size, "format": fmt, "width": w, "height": h, "bytes": len(data)}))
        return

    if not a.out:
        fail("--out is required with --from-eval")
    with open(a.from_eval, "r", encoding="utf-8") as f:
        raw = f.read()
    try:
        parsed = json.loads(raw)
    except ValueError:
        parsed = raw
    if isinstance(parsed, dict) and parsed.get("ok") is False:
        fail("opencli eval failed: %s" % json.dumps(parsed.get("error"), ensure_ascii=False))
    url = find_data_url(parsed)
    if not url:
        fail("no base64 data URL found in %s" % a.from_eval)
    data = base64.b64decode(re.sub(r"\s", "", url.split(",", 1)[1]))
    fmt, w, h = sniff(data)
    if not fmt:
        fail("downloaded bytes are not an image (%d bytes); the URL may need login or has expired" % len(data))
    out = os.path.splitext(a.out)[0] + EXT[fmt]
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    print(json.dumps({"ok": True, "path": out, "format": fmt, "width": w, "height": h, "bytes": len(data)}))


if __name__ == "__main__":
    main()
