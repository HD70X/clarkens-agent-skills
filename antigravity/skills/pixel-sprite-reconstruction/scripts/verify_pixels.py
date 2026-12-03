"""Verify native PNG data, nearest previews, Aseprite exports and layer composites."""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def read_png(path):
    with Image.open(path) as source:
        if source.format != "PNG" or getattr(source, "n_frames", 1) != 1:
            raise ValueError(f"Expected a single-image PNG: {path}")
        return source.convert("RGBA")


def visible_rgba(image):
    rgba = np.array(image)
    rgba[rgba[:, :, 3] == 0, :3] = 0
    return rgba


def pixels_match(left, right):
    return left.size == right.size and np.array_equal(visible_rgba(left), visible_rgba(right))


def composite_matches(native, files):
    composite = Image.new("RGBA", native.size)
    for path in files:
        layer = read_png(path)
        if layer.size != native.size:
            return False
        composite.alpha_composite(layer)
    return pixels_match(native, composite)


def verify(args):
    native = read_png(args.native)
    rgba = np.asarray(native)
    alpha_levels = np.unique(rgba[:, :, 3]).tolist()
    visible = rgba[:, :, 3] > 0
    bounds = native.getchannel("A").getbbox()
    colors = len(np.unique(rgba[:, :, :3][visible], axis=0))
    checks = {
        "canvas": native.size == tuple(args.canvas),
        "visible_content": bounds is not None,
        "alpha": alpha_levels == [255] if args.alpha == "opaque" else set(alpha_levels) <= {0, 255},
    }
    if args.colors is not None:
        checks["palette_budget"] = colors <= args.colors
    if args.bounds is not None:
        checks["content_bounds"] = bounds == tuple(args.bounds)
    if args.preview:
        path, scale = args.preview
        expected_size = (native.width * scale, native.height * scale)
        preview = read_png(path)
        checks["nearest_preview"] = preview.size == expected_size and pixels_match(
            preview, native.resize(expected_size, Image.Resampling.NEAREST)
        )
    if args.roundtrip:
        checks["aseprite_roundtrip"] = pixels_match(native, read_png(args.roundtrip))
    if args.layer:
        checks["layer_composite"] = composite_matches(native, args.layer)
    return {
        "file": str(args.native), "canvas": native.size, "bounds_xyxy_exclusive": bounds,
        "visible_rgb_colors": colors, "alpha_levels": alpha_levels, "checks": checks,
        "data_pass": all(checks.values()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("native", type=Path)
    parser.add_argument("--canvas", nargs=2, type=int, required=True, metavar=("WIDTH", "HEIGHT"))
    parser.add_argument("--alpha", choices=["opaque", "binary"], required=True)
    parser.add_argument("--colors", type=int, help="Maximum visible RGB colors")
    parser.add_argument("--bounds", nargs=4, type=int, metavar=("X0", "Y0", "X1", "Y1"))
    parser.add_argument("--preview", nargs=2, metavar=("PNG", "SCALE"))
    parser.add_argument("--roundtrip", type=Path, help="PNG freshly exported from the saved .aseprite file")
    parser.add_argument("--layer", type=Path, action="append", help="Repeat in back-to-front order")
    args = parser.parse_args()
    if min(args.canvas) < 1 or (args.colors is not None and args.colors < 1):
        parser.error("canvas dimensions and palette budget must be positive")
    if args.preview:
        try:
            path, scale = args.preview[0], int(args.preview[1])
            if scale < 1:
                raise ValueError
        except ValueError:
            parser.error("preview scale must be a positive integer")
        args.preview = (Path(path), scale)
    try:
        report = verify(args)
    except (OSError, ValueError) as error:
        report = {"data_pass": False, "error": str(error)}
    print(json.dumps(report, indent=2))
    return 0 if report["data_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
