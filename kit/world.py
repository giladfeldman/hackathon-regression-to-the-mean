"""The invented world behind this hackathon. No real people: every number comes from this file.

Each made-up student has a skill that does not change. A test score is that skill plus luck on the day.
Nobody is taught or treated between test 1 and test 2.
"""
import functools
import math
import random
from statistics import mean

SEED = 22893         # the same seed gives the same students. Chosen because in this class the extremes move about as far as in the average of many classes
STUDENTS = 200
MEAN = 60            # average skill, in points
SKILL_SD = 8         # how much students differ in skill
LUCK_SD = 8          # how much one test day adds or takes away


def one(x, sign=False):
    """One digit after the point, with halves rounded up as on paper (Python alone would write 6.45 as 6.5 and 3.25 as 3.2)."""
    v = math.copysign(math.floor(abs(x) * 10 + .5 + 1e-9) / 10, x) + 0.0
    return f"{v:+.1f}" if sign else f"{v:.1f}"


def make(seed=SEED, n=STUDENTS, luck_sd=LUCK_SD):
    """A list of (id, test1, test2). The skills stay the same when only luck_sd changes."""
    skill_draw, luck_draw = random.Random(seed), random.Random(seed + 1)
    rows = []
    for i in range(1, n + 1):
        skill = skill_draw.gauss(MEAN, SKILL_SD)
        a, b = luck_draw.gauss(0, 1), luck_draw.gauss(0, 1)
        rows.append((f"S{i:03d}", round(skill + a * luck_sd), round(skill + b * luck_sd)))
    return rows


def lowest(rows, k):
    return sorted(rows, key=lambda r: (r[1], r[0]))[:k]


def highest(rows, k):
    return sorted(rows, key=lambda r: (-r[1], r[0]))[:k]


def summary(rows, group):
    """What happened to one group between the two tests."""
    return {"everyone1": mean(r[1] for r in rows), "everyone2": mean(r[2] for r in rows),
            "test1": mean(r[1] for r in group), "test2": mean(r[2] for r in group),
            "up": sum(r[2] > r[1] for r in group), "down": sum(r[2] < r[1] for r in group),
            "same": sum(r[2] == r[1] for r in group), "n": len(group)}


def split(group, seed):
    """Two random halves: (gets the programme, does not)."""
    order = list(group)
    random.Random(seed).shuffle(order)
    half = len(order) // 2
    return order[:half], order[half:]


def one_study(rows, effect, seed, k=40):
    """Pick the k lowest on test 1, give a random half a programme that adds `effect` points to test 2."""
    a, b = split(lowest(rows, k), seed)
    gain_a = mean(r[2] + effect - r[1] for r in a)
    gain_b = mean(r[2] - r[1] for r in b)
    return {"a1": mean(r[1] for r in a), "a2": mean(r[2] + effect for r in a), "b1": mean(r[1] for r in b),
            "b2": mean(r[2] for r in b), "gain_a": gain_a, "gain_b": gain_b, "difference": gain_a - gain_b}


@functools.lru_cache(maxsize=None)
def many_studies(effect, times=1000):
    """The same study in `times` new invented schools: gain with the programme only, and difference from the comparison group."""
    gains, differences = [], []
    for s in range(times):
        r = one_study(make(seed=10_000 + 2 * s), effect, seed=s)
        gains.append(round(r["gain_a"], 6))               # 6.5 computed as 6.499999999999999 would count as less than 6.5
        differences.append(round(r["difference"], 6))
    return gains, differences


def middle95(values):
    v = sorted(values)
    return v[int(len(v) * .025)], v[int(len(v) * .975) - 1]
