"""Review flags for the Day 24 starter Context."""

import argparse
import json
import math
from pathlib import Path

import numpy as np

from scripts.checks_starter import Context, load_points, load_snapshot
from scripts.prelabel import area, clip, corners


def rule_heading(box, ctx) -> list[str]:
    """Flag axis mismatch. The principal axis has a 180-degree ambiguity."""
    xy = ctx.points_in_box(box)[:, :2].astype(np.float64)
    if len(xy) < 30:
        return []
    xy -= xy.mean(axis=0)
    values, vectors = np.linalg.eigh(xy.T @ xy)
    if values[-1] <= 0 or values[-1] < 1.5 * values[0]:
        return []
    axis = vectors[:, -1]
    axis_yaw = math.atan2(axis[1], axis[0])
    delta = abs(math.remainder(box["yaw"] - axis_yaw, math.pi))
    return ["E1"] if delta > math.radians(30) + 1e-10 else []


def rule_overlap(box, ctx) -> list[str]:
    """Flag each cuboid once when any same-frame BEV IoU exceeds 0.3."""
    footprint = corners(box)
    radius = math.hypot(box["l"], box["w"]) / 2
    for other in ctx.boxes:
        if other["id"] == box["id"] or other["frame"] != box["frame"]:
            continue
        distance = math.hypot(other["x"] - box["x"], other["y"] - box["y"])
        if distance >= radius + math.hypot(other["l"], other["w"]) / 2:
            continue
        intersection = area(clip(footprint, corners(other)))
        union = box["l"] * box["w"] + other["l"] * other["w"] - intersection
        if intersection > 0.3 * union + 1e-10:
            return ["E6"]
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    args = parser.parse_args()
    try:
        frames = load_snapshot(args.snapshot)
        counts = {"cuboid": 0, "rule_heading": 0, "rule_overlap": 0}
        for frame, boxes in frames.items():
            ctx = Context(load_points(args.data_vf, frame), boxes)
            for box in boxes:
                counts["cuboid"] += 1
                counts["rule_heading"] += bool(rule_heading(box, ctx))
                counts["rule_overlap"] += bool(rule_overlap(box, ctx))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
