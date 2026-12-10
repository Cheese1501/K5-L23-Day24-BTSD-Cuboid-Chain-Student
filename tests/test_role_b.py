"""Synthetic checks for the three candidate flags and two schedule rotations."""
import csv
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CHECKS = ROOT / "ket-qua" / "checks.py"
SPEC = importlib.util.spec_from_file_location("role_b_checks", CHECKS)
qc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(qc)


def car(ident, **kwargs):
    return dict(id=ident, x=0., y=0., z=0., l=4.4, w=1.8, h=1.5,
                yaw=0., cls="Car", occluded=False) | kwargs


def line_cloud():
    points = np.zeros((30, 4))
    points[:, 1] = np.linspace(-.85, .85, 30)
    return points


class RoleBTests(unittest.TestCase):
    def test_duplicate_one_candidate_and_excludes_different_height(self):
        a, b, c = car("a"), car("b", x=.15), car("c", z=3)
        ctx = qc.Context(line_cloud(), [a, b, c])
        self.assertEqual([qc.rule_dup(obj, ctx) for obj in (a, b, c)], [[], ["E6"], []])

    def test_yaw_axis_mismatch_and_front_back_ambiguity(self):
        for yaw, expected in [(0, ["E1"]), (math.pi/2, []), (-math.pi/2, [])]:
            a = car("a", yaw=yaw)
            self.assertEqual(qc.rule_yaw_axis(a, qc.Context(line_cloud(), [a])), expected)

    def test_center_confident_cluster_only(self):
        road = np.array([[x,y,-.75,1] for x in np.linspace(-3,3,24) for y in (-2,2)])
        a = car("a")
        for offset, expected in [(1., ["E7"]), (0., [])]:
            cluster = np.array([[x+offset,y,0,1] for x in np.linspace(-.1,.1,5)
                                for y in np.linspace(-.1,.1,5)])
            self.assertEqual(qc.rule_center(a, qc.Context(np.vstack([road,cluster]), [a])), expected)

    def test_schedules_preserve_frames_and_swap_reviewers(self):
        with tempfile.TemporaryDirectory() as d:
            t = Path(d)
            frames = t/"frames.txt"
            frames.write_text("\n".join(f"s01f{i:02}" for i in range(24)) + "\n")
            cmd = [sys.executable, ROOT/"scripts/prepare_role_b.py", frames, "--group", "TEST",
                   "--seed", "123", "--out", t/"out"]
            subprocess.run(cmd, check=True, capture_output=True)
            def read(filename):
                return list(csv.DictReader((t/"out"/filename).read_text().splitlines()))
            r1, r2 = read("schedule.csv"), read("schedule_r2.csv")
            self.assertEqual([(r["T"],r["K1"],r["K2"]) for r in r1],
                             [("A","B","C"),("B","C","D"),("C","D","A"),("D","A","B")])
            for before, after in zip(r1, r2):
                self.assertEqual((before["T"],before["K1"],before["K2"],before["frames"]),
                                 (after["T"],after["K2"],after["K1"],after["frames"]))
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)

    def test_script_eval_runs_new_checks_with_audit(self):
        with tempfile.TemporaryDirectory() as d:
            t = Path(d)
            lidar = t/"vf"/"sequence_01"/"lidar"
            lidar.mkdir(parents=True)
            line_cloud().astype("<f4").tofile(lidar/"000.bin")
            for stage in ("T", "K1"):
                (t/f"r1_L1_{stage}.csv").write_text(
                    "frame,id,class,x,y,z,l,w,h,yaw,occluded\n"
                    "s01f00,a,Car,0,0,0,4.4,1.8,1.5,0,0\ns01f00,b,Car,0.15,0,0,4.4,1.8,1.5,0,0\n")
            audit = t/"audit.csv"
            audit.write_text("round,lat,frame,box_id,luot,ma_loi\n1,L1,s01f00,a,2,E1\n1,L1,s01f00,b,2,E6\n")
            out = subprocess.check_output([sys.executable,ROOT/"scripts/script_eval.py",CHECKS,audit,
                                           "--snapshots",t,"--data-vf",t/"vf","--round","1"], text=True)
            result = json.loads(out)
            self.assertEqual((result["khop"],result["audit_so_duoc"]), (2,2))
            for rule in ("R_DUP", "R_YAW_AXIS"):
                self.assertEqual(result["theo_luat"][rule]["khop"], 1)
