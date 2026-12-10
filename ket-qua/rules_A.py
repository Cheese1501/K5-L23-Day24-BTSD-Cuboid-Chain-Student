"""Hai luật của A (guideline owner) cho checks.py.

B đã có rule_yaw_axis (E1) và rule_dup (E6 chồng hộp), nên A không gộp
luật hướng/chồng hộp cũ nữa. Hai luật dưới đây bắt lỗi E6 mà 6 luật của B
chưa bắt, rút từ đề xuất ĐX-01 và ĐX-03 trong cr_form.csv.

Cả hai chỉ dùng ctx.points, ctx.footprint, ctx.points_in_box: có trong
Context của scripts/checks_starter.py lẫn ket-qua/checks.py. B chép nguyên
hai hàm rule_* (và hằng số) vào checks.py là chạy.

Chạy thử, kèm đối chiếu nhãn soát camera của A trên L1:
  python ket-qua/rules_A.py ket-qua/snapshots/r0_L1.csv --data-vf Data-VF \
      --review ket-qua/bang-chung/A_L1_soat_camera.csv
"""

import argparse
import csv
import importlib.util
import json
import math
from pathlib import Path
import sys

import numpy as np

EGO_RADIUS = 2.5     # m: tâm hộp gần gốc LiDAR hơn mức này là hộp trùm xe ego
RING_MARGIN = 0.6    # m: bề dày vành quanh hộp
RING_RATIO = 0.3     # điểm trong vành / điểm trong hộp
RING_MIN = 5         # vành phải có ít nhất 5 điểm mới xét


def rule_ego(box, ctx):
    """E6 (R-N38-08 đề xuất): hộp có tâm BEV cách gốc LiDAR < 2,5 m."""
    return ["E6"] if math.hypot(box["x"], box["y"]) < EGO_RADIUS else []


def rule_clutter(box, ctx):
    """E6 (R-N38-02 đề xuất): hộp nằm trong đám điểm liền (bụi, cây, hàng rào).

    Vật thật đứng tách khỏi xung quanh: vành 0,6 m quanh hộp, cùng tầm cao,
    gần như trống. Hộp ma trên bụi cây có vành dày điểm như bên trong hộp.
    """
    if math.hypot(box["x"], box["y"]) < EGO_RADIUS:
        return []
    u, v = ctx.footprint(box)
    z = ctx.points[:, 2]
    level = np.abs(z - box["z"]) <= box["h"] / 2
    inside = (u <= box["l"] / 2) & (v <= box["w"] / 2)
    ring = (u <= box["l"] / 2 + RING_MARGIN) & (v <= box["w"] / 2 + RING_MARGIN) & ~inside & level
    n_ring = int(np.count_nonzero(ring))
    n_in = len(ctx.points_in_box(box))
    return ["E6"] if n_ring >= RING_MIN and n_ring > RING_RATIO * max(n_in, 1) else []


RULES = (rule_ego, rule_clutter)


def _starter():
    """Nạp scripts/checks_starter.py theo đường dẫn (tránh trùng gói 'scripts')."""
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root))
    spec = importlib.util.spec_from_file_location("checks_starter_A", root / "scripts" / "checks_starter.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--review", type=Path, help="CSV soát camera (cột id, ket_luan) để tính tp/fp")
    args = parser.parse_args()
    starter = _starter()
    truth = {}
    if args.review:
        with args.review.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                if row["ket_luan"].startswith("dung"):
                    truth[row["id"]] = False
                elif row["ket_luan"].startswith("xoa"):
                    truth[row["id"]] = True
    result = {"cuboid": 0}
    for rule in RULES:
        result[rule.__name__] = {"co": 0, "dung": 0, "nham": 0, "chua_soat": 0}
    caught = set()
    for frame, boxes in starter.load_snapshot(args.snapshot).items():
        ctx = starter.Context(starter.load_points(args.data_vf, frame), boxes)
        for box in boxes:
            result["cuboid"] += 1
            for rule in RULES:
                if not rule(box, ctx):
                    continue
                stat = result[rule.__name__]
                stat["co"] += 1
                label = truth.get(box["id"])
                stat["chua_soat" if label is None else "dung" if label else "nham"] += 1
                if label:
                    caught.add(box["id"])
    if truth:
        result["can_xoa_theo_soat"] = sum(truth.values())
        result["hai_luat_bat_duoc"] = len(caught)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
