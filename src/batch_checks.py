"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

MIN_CLASS_N = 12


def _yaw_diff(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def batch_rule_base(lot, ctx):
    """L-Z: check median (base - ground_z) and median base against REF_BASE on classes with n >= 12."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        grp = [b for b in lot if b["label"] == cls]
        if not grp:
            continue
        key = cls.lower()
        evidence[f"n_{key}"] = len(grp)
        if len(grp) < MIN_CLASS_N:
            continue
        med_base = round(statistics.median(base(b) for b in grp), 3)
        evidence[f"median_base_{key}"] = med_base
        evidence[f"ref_base_{key}"] = ref
        diffs = []
        for b in grp:
            gz = ctx.ground_z(b)
            if gz is not None:
                diffs.append(base(b) - gz)
        if len(diffs) >= MIN_CLASS_N:
            med_dg = round(statistics.median(diffs), 3)
            e2_rate = round(sum(abs(d) > 0.3 for d in diffs) / len(diffs), 3)
            evidence[f"median_base_minus_ground_{key}"] = med_dg
            evidence[f"e2_rate_{key}"] = e2_rate
            if abs(med_dg) > 0.35:
                flag = True
        elif abs(med_base - ref) > 0.30:
            flag = True
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """L-SIZE: check median (l, w, h) vs Table 4.3 and E3 rate on classes with n >= 12."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        grp = [b for b in lot if b["label"] == cls]
        if len(grp) < MIN_CLASS_N:
            continue
        key = cls.lower()
        med_l = round(statistics.median(b["l"] for b in grp), 3)
        med_w = round(statistics.median(b["w"] for b in grp), 3)
        med_h = round(statistics.median(b["h"] for b in grp), 3)
        in_43 = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", bounds)) for b in grp) / len(grp)
        e3 = sum(len(rule_size(b, ctx)) > 0 for b in grp) / len(grp)
        med_out = any(not (lo <= val <= hi) for val, (lo, hi) in zip((med_l, med_w, med_h), bounds))
        evidence[f"n_{key}"] = len(grp)
        evidence[f"median_lwh_{key}"] = [med_l, med_w, med_h]
        evidence[f"in_table_4_3_{key}"] = round(in_43, 3)
        evidence[f"e3_rate_{key}"] = round(e3, 3)
        if med_out and (in_43 < 0.25 or e3 >= 0.30):
            flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def _xy_grid_shift(boxes, ctx):
    """Find (dx, dy) maximizing above-ground LiDAR points inside boxes using coarse-then-fine grid."""
    def count_at(dx0, dy0):
        total = 0
        for b in boxes:
            pts = ctx.points(b["frame"])
            ddx = pts[:, 0] - (b["x"] + dx0)
            ddy = pts[:, 1] - (b["y"] + dy0)
            c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
            u = np.abs(c * ddx + s * ddy)
            v = np.abs(-s * ddx + c * ddy)
            z_lo = b["z"] - b["h"] / 2 + 0.25
            z_hi = b["z"] + b["h"] / 2
            m = (u <= b["l"] / 2) & (v <= b["w"] / 2) & (pts[:, 2] >= z_lo) & (pts[:, 2] <= z_hi)
            total += int(np.count_nonzero(m))
        return total

    zero_cnt = count_at(0.0, 0.0)
    best_cnt, best_dx, best_dy = zero_cnt, 0.0, 0.0
    for dx0 in np.round(np.arange(-0.8, 0.81, 0.2), 2):
        for dy0 in np.round(np.arange(-0.8, 0.81, 0.2), 2):
            c = count_at(float(dx0), float(dy0))
            if c > best_cnt:
                best_cnt, best_dx, best_dy = c, float(dx0), float(dy0)
    cx, cy = best_dx, best_dy
    for dx0 in np.round(np.arange(cx - 0.15, cx + 0.16, 0.05), 2):
        for dy0 in np.round(np.arange(cy - 0.15, cy + 0.16, 0.05), 2):
            c = count_at(float(dx0), float(dy0))
            if c > best_cnt:
                best_cnt, best_dx, best_dy = c, float(dx0), float(dy0)
    gain = (best_cnt - zero_cnt) / max(zero_cnt, 1)
    return round(best_dx, 2), round(best_dy, 2), zero_cnt, best_cnt, round(gain, 3)


def batch_rule_xy(lot, ctx):
    """L-XY: detect whole-lot horizontal offset (dx, dy) consistent across >= 2 classes (n >= 12)."""
    evidence = {}
    candidates = []
    for cls in SIZES:
        grp = [b for b in lot if b["label"] == cls]
        if len(grp) < MIN_CLASS_N:
            continue
        dx, dy, c0, c1, gain = _xy_grid_shift(grp, ctx)
        key = cls.lower()
        evidence[f"shift_{key}"] = [dx, dy]
        evidence[f"pts_{key}"] = [c0, c1]
        evidence[f"gain_{key}"] = gain
        if math.hypot(dx, dy) >= 0.25 and gain >= 0.15:
            candidates.append((cls, dx, dy, gain))
    flag = False
    if len(candidates) >= 2:
        for i in range(len(candidates)):
            for j in range(i + 1, len(candidates)):
                if math.hypot(candidates[i][1] - candidates[j][1], candidates[i][2] - candidates[j][2]) <= 0.30:
                    flag = True
    if flag:
        dx_all, dy_all, a0, a1, again = _xy_grid_shift(lot, ctx)
        evidence["shift_all"] = [dx_all, dy_all]
        evidence["pts_all"] = [a0, a1]
        evidence["gain_all"] = again
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """L-YAW: check Cyclist lane-direction flip + Car neighbor yaw, and Car 90-deg rotation."""
    evidence, flag = {}, False

    # 1) Cyclist orientation against road traffic lanes (y<0 right lane -> +x, y>3 left lane -> -x)
    #    and nearest Car within 8 m (ctx.neighbors).
    cycs = [b for b in lot if b["label"] == "Cyclist"]
    if len(cycs) >= MIN_CLASS_N:
        aligned = [b for b in cycs if abs(math.cos(b["yaw"])) > 0.7 and (b["y"] < 0 or b["y"] > 3)]
        wrong_lane = sum(
            (b["y"] < 0 and math.cos(b["yaw"]) < -0.7) or (b["y"] > 3 and math.cos(b["yaw"]) > 0.7)
            for b in aligned
        )
        pairs, opp_car = 0, 0
        for b in cycs:
            cars = [n for n in ctx.neighbors(b, 8.0) if n["label"] == "Car"]
            if cars:
                nearest = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
                pairs += 1
                if _yaw_diff(b["yaw"], nearest["yaw"]) > math.radians(135):
                    opp_car += 1
        opp_lane_rate = round(wrong_lane / len(aligned), 3) if aligned else 0.0
        opp_car_rate = round(opp_car / pairs, 3) if pairs else 0.0
        evidence["cyclist_lane_aligned_n"] = len(aligned)
        evidence["cyclist_lane_opposite_n"] = wrong_lane
        evidence["cyclist_lane_opposite_rate"] = opp_lane_rate
        evidence["cyclist_vs_car8m_pairs"] = pairs
        evidence["cyclist_vs_car8m_opp_rate"] = opp_car_rate
        if len(aligned) >= 10 and opp_lane_rate >= 0.65:
            flag = True

    # 2) Car 90-deg rotation check via point spread along local u vs v axes
    cars = [b for b in lot if b["label"] == "Car"]
    if len(cars) >= MIN_CLASS_N:
        rot90, rot_n = 0, 0
        for b in cars:
            pts = ctx.points(b["frame"])
            rad = max(b["l"], b["w"]) / 2
            gz = ctx.ground_z(b)
            g_ref = gz if gz is not None else REF_BASE["Car"]
            dx, dy = pts[:, 0] - b["x"], pts[:, 1] - b["y"]
            c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
            u = c * dx + s * dy
            v = -s * dx + c * dy
            m = (np.abs(u) <= rad) & (np.abs(v) <= rad) & (pts[:, 2] > g_ref + 0.35) & (pts[:, 2] < g_ref + 2.5)
            if int(np.count_nonzero(m)) >= 20:
                rot_n += 1
                su = float(np.percentile(u[m], 95) - np.percentile(u[m], 5))
                sv = float(np.percentile(v[m], 95) - np.percentile(v[m], 5))
                if sv > su * 1.15:
                    rot90 += 1
        rot_rate = round(rot90 / rot_n, 3) if rot_n else 0.0
        evidence["car_rot90_n"] = rot_n
        evidence["car_rot90_rate"] = rot_rate
        if rot_n >= MIN_CLASS_N and rot_rate >= 0.50:
            flag = True

    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def batch_rule_box_flags(lot, ctx):
    """L-OTHER: aggregate per-box E2/E3/E6 flag rates per class (n >= 12); flag if E6 >= 50%."""
    evidence, flag = {}, False
    for cls in SIZES:
        grp = [b for b in lot if b["label"] == cls]
        if len(grp) < MIN_CLASS_N:
            continue
        key = cls.lower()
        e2 = sum(bool(rule_base(b, ctx)) for b in grp) / len(grp)
        e3 = sum(bool(rule_size(b, ctx)) for b in grp) / len(grp)
        e6 = sum(bool(rule_points(b, ctx)) for b in grp) / len(grp)
        evidence[f"rates_{key}"] = {"n": len(grp), "E2": round(e2, 3), "E3": round(e3, 3), "E6": round(e6, 3)}
        if e6 >= 0.50:
            flag = True
    return {"flag": flag, "type": "L-OTHER" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
