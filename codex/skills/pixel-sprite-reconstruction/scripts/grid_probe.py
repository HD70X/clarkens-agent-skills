"""Estimate candidate pixel-grid periods and draw a separate diagnostic overlay."""

import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


def axis_candidates(rgb, opaque, axis, origin, pitches, threshold):
    color_step = np.max(np.abs(np.diff(rgb, axis=axis)), axis=2)
    opaque_pair = np.take(opaque, range(opaque.shape[axis] - 1), axis=axis)
    opaque_pair &= np.take(opaque, range(1, opaque.shape[axis]), axis=axis)
    profile = ((color_step >= threshold) & opaque_pair).sum(axis=1 - axis)
    nonzero = np.flatnonzero(profile)
    total = int(profile.sum())
    if len(nonzero) < 3:
        return {"edge_count": total, "edge_positions": len(nonzero), "candidates": []}

    positions = nonzero + 1 + origin
    weights = profile[nonzero]
    pitches = pitches[pitches * 3 <= positions[-1] - positions[0]]
    signals = [np.dot(weights, np.exp(positions * (2j * np.pi / p))) for p in pitches]
    scores = np.abs(signals) / total
    peaks = [
        i for i, score in enumerate(scores)
        if (i == 0 or score > scores[i - 1])
        and (i == len(scores) - 1 or score >= scores[i + 1])
    ]
    candidates = []
    for i in sorted(peaks, key=lambda i: scores[i], reverse=True)[:5]:
        pitch = float(pitches[i])
        candidates.append({
            "pitch": round(pitch, 4),
            "phase": round(float((np.angle(signals[i]) * pitch / (2 * np.pi)) % pitch), 4),
            "coherence": round(float(scores[i]), 4),
        })
    return {"edge_count": total, "edge_positions": len(nonzero), "candidates": candidates}


def draw_overlay(crop, region, grid, output):
    x0, y0, x1, y1 = region
    px, py, ox, oy = grid
    result = Image.alpha_composite(Image.new("RGBA", crop.size, (37, 40, 45, 255)), crop)
    lines = Image.new("RGBA", crop.size)
    draw = ImageDraw.Draw(lines)
    for pitch, phase, start, end, axis in ((px, ox, x0, x1, "x"), (py, oy, y0, y1, "y")):
        for index in range(math.ceil((start - phase) / pitch), math.ceil((end - phase) / pitch)):
            position = round(phase + index * pitch - start)
            if axis == "x":
                draw.line((position, 0, position, crop.height - 1), fill=(20, 255, 220, 126))
            else:
                draw.line((0, position, crop.width - 1, position), fill=(255, 100, 213, 126))
    with output.open("xb") as target:
        Image.alpha_composite(result, lines).save(target, format="PNG")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--region", nargs=4, type=int, metavar=("X0", "Y0", "X1", "Y1"))
    parser.add_argument("--pitch-range", nargs=2, type=float, default=(2, 24), metavar=("MIN", "MAX"))
    parser.add_argument("--threshold", type=int, default=24, help="Minimum RGB channel step (1–255)")
    parser.add_argument("--overlay", type=Path, help="New PNG path, with existing parent directory")
    parser.add_argument("--overlay-grid", nargs=4, type=float, metavar=("PX", "PY", "OX", "OY"))
    args = parser.parse_args()
    low, high = args.pitch_range
    if not (math.isfinite(low) and math.isfinite(high) and 2 <= low < high and high - low <= 100):
        parser.error("pitch range needs 2 <= MIN < MAX and span <= 100")
    if not 1 <= args.threshold <= 255:
        parser.error("threshold must be within 1–255")
    if args.overlay_grid and (
        not args.overlay or not all(map(math.isfinite, args.overlay_grid)) or min(args.overlay_grid[:2]) < 1
    ):
        parser.error("overlay grid needs an output path, finite values and pitches >= 1")
    with Image.open(args.source) as source:
        region = args.region or [0, 0, source.width, source.height]
        x0, y0, x1, y1 = region
        if not (0 <= x0 < x1 <= source.width and 0 <= y0 < y1 <= source.height):
            parser.error("region must be nonempty and inside the source")
        crop = source.crop(region).convert("RGBA")
    rgba = np.asarray(crop)
    rgb = rgba[:, :, :3].astype(np.int16)
    opaque = rgba[:, :, 3] >= 240
    pitches = np.linspace(low, high, math.ceil((high - low) / 0.02) + 1)
    x = axis_candidates(rgb, opaque, 1, x0, pitches, args.threshold)
    y = axis_candidates(rgb, opaque, 0, y0, pitches, args.threshold)
    report = {"source": str(args.source), "region": region, "x": x, "y": y,
              "note": "Candidate periods require visual confirmation; the overlay is diagnostic."}
    if args.overlay:
        grid = args.overlay_grid
        if grid is None and x["candidates"] and y["candidates"]:
            best_x, best_y = x["candidates"][0], y["candidates"][0]
            grid = [best_x["pitch"], best_y["pitch"], best_x["phase"], best_y["phase"]]
        if grid is not None:
            draw_overlay(crop, region, grid, args.overlay)
            report.update(overlay=str(args.overlay), overlay_grid_xy_pitch_xy_phase=grid)
        else:
            report["overlay_error"] = "Insufficient repeated edges; inspect the image or pass --overlay-grid."
    print(json.dumps(report, indent=2))
    return 2 if "overlay_error" in report else 0


if __name__ == "__main__":
    raise SystemExit(main())
