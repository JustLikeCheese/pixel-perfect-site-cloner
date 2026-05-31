#!/usr/bin/env python3
"""Compare two screenshots and optionally write a visual diff.

Requires Pillow:
    python -m pip install pillow
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare screenshot pixels.")
    parser.add_argument("source", type=Path, help="Reference/source screenshot")
    parser.add_argument("local", type=Path, help="Local implementation screenshot")
    parser.add_argument("--diff", type=Path, help="Optional output diff PNG")
    parser.add_argument("--threshold", type=int, default=8, help="Per-channel delta counted as changed")
    args = parser.parse_args()

    try:
        from PIL import Image, ImageChops
    except ImportError:
        print("Pillow is required. Install with: python -m pip install pillow", file=sys.stderr)
        return 2

    source = Image.open(args.source).convert("RGBA")
    local = Image.open(args.local).convert("RGBA")

    width = max(source.width, local.width)
    height = max(source.height, local.height)

    if source.size != local.size:
        padded_source = Image.new("RGBA", (width, height), (255, 0, 255, 255))
        padded_local = Image.new("RGBA", (width, height), (0, 255, 255, 255))
        padded_source.paste(source, (0, 0))
        padded_local.paste(local, (0, 0))
        source, local = padded_source, padded_local

    changed = 0
    total = width * height
    src_px = source.load()
    loc_px = local.load()

    diff = Image.new("RGBA", (width, height), (0, 0, 0, 255))
    diff_px = diff.load()

    for y in range(height):
        for x in range(width):
            s = src_px[x, y]
            l = loc_px[x, y]
            delta = max(abs(s[i] - l[i]) for i in range(4))
            if delta > args.threshold:
                changed += 1
                diff_px[x, y] = (255, min(delta * 4, 255), 0, 255)
            else:
                gray = int(sum(s[:3]) / 3)
                diff_px[x, y] = (gray, gray, gray, 80)

    percent = (changed / total) * 100 if total else 0
    exact = "yes" if changed == 0 else "no"
    print(f"size={width}x{height}")
    print(f"changed_pixels={changed}")
    print(f"changed_percent={percent:.4f}")
    print(f"exact_match={exact}")

    if args.diff:
        args.diff.parent.mkdir(parents=True, exist_ok=True)
        diff.save(args.diff)
        print(f"diff={args.diff}")

    return 0 if changed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
