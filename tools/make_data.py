"""Write the data file the learner uses, and the numbers the slides and the two tasks show.

    python tools/make_data.py            write kit/data/scores.csv, slides/means.json and slides/luck.json
    python tools/make_data.py --show     print the numbers used in the texts
"""
import csv
import json
import random
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "kit"))
import world  # noqa: E402


def moves():
    """How far the 20 lowest move up, for each amount of luck."""
    out = {}
    for sd in (0, 4, 8, 16):
        rows = world.make(luck_sd=sd)
        s = world.summary(rows, world.lowest(rows, 20))
        out[sd] = float(world.one(s["test2"] - s["test1"]))
    return out


def as_large_by_luck(a, b, times=1000):
    """How often a new lot among the same people gives a difference at least as large as the one between a and b."""
    seen, everybody, r, n = abs(mean(a) - mean(b)), a + b, random.Random(1), 0
    for _ in range(times):
        r.shuffle(everybody)
        n += abs(mean(everybody[:len(a)]) - mean(everybody[len(a):])) >= seen - 1e-9
    return n


def task_numbers():
    """Invented scenarios for the two short tasks, each made by simulation with NO effect except where a task says so."""
    out = {}
    for name, seed, lot, side in (("before", 71, 71, "low"), ("after", 72, 80, "high")):
        rows = world.make(seed=seed, n=300)
        pick = world.lowest(rows, 30) if side == "low" else world.highest(rows, 30)
        s = world.summary(rows, pick)
        # the fair comparison: half of a random set gets a programme that truly adds 6 points
        a, b = world.split(rows[:60], lot)
        out[name] = {"picked1": round(s["test1"]), "picked2": round(s["test2"]),
                     "prog1": round(mean(r[1] for r in a)), "prog2": round(mean(r[2] + 6 for r in a)),
                     "ctrl1": round(mean(r[1] for r in b)), "ctrl2": round(mean(r[2] for r in b)),
                     "by_luck": as_large_by_luck([r[2] + 6 - r[1] for r in a], [r[2] - r[1] for r in b])}
    return out


def main():
    if "--show" in sys.argv:
        print(json.dumps({"rise_of_20_lowest_by_luck": moves(), "tasks": task_numbers()}, indent=1))
        return
    with open(ROOT / "kit" / "data" / "scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["student", "test1", "test2"])
        w.writerows(world.make())
    rows = world.make()
    s = world.summary(rows, world.lowest(rows, 20))
    (ROOT / "slides" / "means.json").write_bytes((json.dumps([
        {"name": "20 lowest", "values": [float(world.one(s["test1"])), float(world.one(s["test2"]))]},
        {"name": "Everyone", "values": [float(world.one(s["everyone1"])), float(world.one(s["everyone2"]))]}]) + "\n").encode("utf-8"))
    (ROOT / "slides" / "luck.json").write_bytes((json.dumps([{"name": "Points the 20 lowest rise", "values": list(moves().values())}]) + "\n").encode("utf-8"))
    print("wrote kit/data/scores.csv, slides/means.json, slides/luck.json")


if __name__ == "__main__":
    main()
