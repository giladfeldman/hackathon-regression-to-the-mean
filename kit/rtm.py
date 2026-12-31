"""Run one experiment of the hackathon. The AI runs these lines for you; the menu (menu.py) does the same without an AI.

    python rtm.py five  --guess "..."                 the five lowest scorers, then their second scores
    python rtm.py worst --guess "..."                 the 20 lowest scorers on test 1, measured again
    python rtm.py best  --guess "..."                 the 20 highest scorers
    python rtm.py worst --pick 5 --guess "..."        another number of students (2 to 100), also for best
    python rtm.py luck  --luck 0 --guess "..."        a world with more or less luck (0, 4, 8, 16)
    python rtm.py compare --effect 0 --guess "..."    a comparison group, and a programme whose true effect you set (0, 5, 10)
    python rtm.py compare --effect 0 --split 2 --guess "..."    the same, with another random split
    python rtm.py restore                             put the original data file back

--guess is your own answer, written before you see the result ("skip" is allowed). It is saved in MY-NOTES.txt.
"""
import argparse
import csv
import sys
from datetime import date
from pathlib import Path
from statistics import mean

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import world  # noqa: E402
from world import one  # noqa: E402

KIT = Path(__file__).resolve().parent
NOTES = KIT.parent / "MY-NOTES.txt"
DATA = KIT / "data" / "scores.csv"
BACK = "To get the original back: choose 11 in the menu, or run: python rtm.py restore"
CHANGED = "NOTE: kit/data/scores.csv is not the file that came with this hackathon, so the numbers differ from the guide.\n" + BACK

LOCKED = "The data file could not be written. Close it if it is open in a spreadsheet, or move the folder to Documents, and try again."


class Problem(Exception):
    """Something the learner can put right; the text says how."""


def load(path=None):
    path = path or DATA
    try:
        with open(path, encoding="utf-8-sig", newline="") as f:
            rows = [(r["student"], int(r["test1"]), int(r["test2"])) for r in csv.DictReader(f)]
    except FileNotFoundError:
        raise Problem(f"The data file kit/data/{path.name} is missing.\n{BACK}")
    except (OSError, KeyError, TypeError, ValueError, csv.Error):
        raise Problem("The data file kit/data/scores.csv cannot be read: it needs the columns student, test1 and test2, "
                      f"separated by commas, with a whole number in every row.\n{BACK}")
    if len(rows) < 100:
        raise Problem(f"The data file kit/data/scores.csv has only {len(rows)} students; the experiments need at least 100.\n{BACK}")
    return rows


def restore():
    """Puts the shipped data back; a changed file is kept under another name."""
    try:
        if load() == world.make():
            return "The data file is the original one already; nothing was changed."
    except Problem:
        pass
    DATA.parent.mkdir(exist_ok=True)
    kept = ""
    if DATA.exists():
        n = 1
        while (old := DATA.with_name(f"scores-changed-{n}.csv")).exists():
            n += 1
        DATA.rename(old)
        kept = f" Your changed file is now kit/data/{old.name}."
    with open(DATA, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["student", "test1", "test2"])
        w.writerows(world.make())
    return "The original data file is back." + kept


def group_lines(s, name):
    return [f"Everyone:                    test 1 average {one(s['everyone1'])}   test 2 average {one(s['everyone2'])}",
            f"The {s['n']} {name} on test 1:  test 1 average {one(s['test1'])}   test 2 average {one(s['test2'])}",
            f"Of these {s['n']}: {s['up']} went up, {s['down']} went down, {s['same']} stayed the same.",
            "Nobody was taught or treated between the two tests."]


def five(_, rows):
    return (["The five lowest scores on test 1, and the same five students on test 2:", "student  test 1  test 2"]
            + [f"{i}     {a:>4}    {b:>4}" for i, a, b in world.lowest(rows, 5)]
            + ["Now work out the two averages yourself: add the five numbers and divide by 5."])


def worst(o, rows):
    return group_lines(world.summary(rows, world.lowest(rows, o.pick or 20)), "lowest")


def best(o, rows):
    return group_lines(world.summary(rows, world.highest(rows, o.pick or 20)), "highest")


def luck(o, _):
    rows = world.make(luck_sd=o.luck)
    s = world.summary(rows, world.lowest(rows, 20))
    return [f"Luck on a test day: {o.luck} points (the data file uses {world.LUCK_SD}). Same 200 students, same skills. The 20 lowest are not the same people in every world: with more luck, the lowest scores are lower."] + group_lines(s, "lowest")


def compare(o, rows):
    r = world.one_study(rows, o.effect, seed=o.split or 1)
    gains, diffs = world.many_studies(o.effect)
    (g_low, g_high), (d_low, d_high) = world.middle95(gains), world.middle95(diffs)
    return [f"The 40 lowest on test 1 were split by lot into two groups of 20. True effect of the programme: {o.effect} points.",
            f"With the programme:     before {one(r['a1'])}   after {one(r['a2'])}   change {one(r['gain_a'], True)}",
            f"Without the programme:  before {one(r['b1'])}   after {one(r['b2'])}   change {one(r['gain_b'], True)}",
            f"Difference between the two changes: {one(r['difference'], True)}",
            "",
            "The same study in 1000 new invented schools:",
            f"  change with the programme alone: average {one(mean(gains), True)}, 95 in 100 between {one(g_low, True)} and {one(g_high, True)}",
            f"  difference from the comparison:  average {one(mean(diffs), True)}, 95 in 100 between {one(d_low, True)} and {one(d_high, True)}"] + found(o.effect, diffs)


def found(effect, diffs):
    """How often one school shows more than luck alone would."""
    if not effect:
        return []
    low, high = world.middle95(world.many_studies(0)[1])
    return ["", f"A programme that adds 0 points gives differences between {one(low, True)} and {one(high, True)} in 95 of 100 schools: that is luck alone.",
            f"This programme gave more than {one(high, True)} in {sum(d > high for d in diffs)} of the 1000 schools, a difference that luck alone rarely gives.",
            "In the other schools the difference was one that luck alone gives too. That is unclear evidence, not evidence that the programme does nothing."]


COMMANDS = {"five": five, "worst": worst, "best": best, "luck": luck, "compare": compare}
OPTIONS = {"five": (), "worst": ("pick",), "best": ("pick",), "luck": ("luck",), "compare": ("effect", "split")}


def readable(path):
    """The learner's notes as text, or None when they were saved in another encoding."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""
    except (OSError, UnicodeDecodeError):
        return None
    return None if "\0" in text else text


def heading(what, o):
    """How one run is named in the notes; the same run always gets the same name."""
    extra = {"luck": f" luck {o.luck}", "compare": f" effect {o.effect}, split {o.split or 1}"}.get(what, "")
    return what + extra + (f" pick {o.pick}" if o.pick and o.pick != 20 else "")


def done():
    """The runs that already stand in the notes."""
    text = ""
    for p in (NOTES, NOTES.with_name("MY-NOTES-2.txt")):
        try:
            raw = p.read_bytes()
        except OSError:
            continue
        text += raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8", errors="replace") + "\n"
    return {line[4:].rsplit(" (", 1)[0] for line in text.splitlines() if line.startswith("--- ")}


def note(what, guess, lines):
    """Adds to the learner's own notes; never overwrites them. Returns what the learner must know, or ''."""
    guess = " ".join(guess.split())
    label = "No guess written" if guess == "skip" else "My guess this time (I had already seen a result of this step)" if what in done() else "My guess first"
    text = f"\n--- {what} ({date.today().isoformat()})\n{label}: {guess}\n" + "\n".join(lines) + "\n"
    for p in (NOTES, NOTES.with_name("MY-NOTES-2.txt")):
        if readable(p) is None:
            continue
        try:
            with open(p, "a", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            continue
        return "" if p == NOTES else f"({NOTES.name} is locked or was saved in another format, so this result was added to {p.name}.)"
    return "(Your notes could not be saved. Copy the result above, or move the whole folder to Documents and try again.)"


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("what", choices=[*COMMANDS, "restore"])
    a.add_argument("--guess", help="your answer before you see the result, or 'skip'")
    a.add_argument("--luck", type=int, choices=[0, 4, 8, 16])
    a.add_argument("--effect", type=int, choices=[0, 5, 10])
    a.add_argument("--split", type=int, help="1, 2, 3 ...: another number gives another random split")
    a.add_argument("--pick", type=int, help="how many students are picked, 2 to 100")
    o = a.parse_args(argv)
    if o.what == "restore":
        try:
            print(restore())
        except OSError:
            print(LOCKED)
            return 1
        return 0
    if o.guess is None:
        a.error("--guess is needed: the learner's own answer before the result, or 'skip'")
    for name in ("luck", "effect", "split", "pick"):
        if getattr(o, name) is not None and name not in OPTIONS[o.what]:
            a.error(f"--{name} does nothing in '{o.what}'; leave it out")
    if o.what == "luck" and o.luck is None:
        a.error("--luck is needed: 0, 4, 8 or 16")
    if o.what == "compare" and o.effect is None:
        a.error("--effect is needed: 0, 5 or 10")
    if o.split is not None and o.split < 1:
        a.error("--split is 1, 2, 3 or another whole number above 0")
    if o.pick is not None and not 2 <= o.pick <= 100:
        a.error("--pick is a number from 2 to 100")
    try:
        rows = None if o.what == "luck" else load()
    except Problem as e:
        print(e)
        return 1
    lines = COMMANDS[o.what](o, rows)
    if rows is not None and rows != world.make():
        lines = [CHANGED, ""] + lines
    print(f"Your guess: {o.guess}\n")
    print("\n".join(lines))
    message = note(heading(o.what, o), o.guess, lines)
    if message:
        print("\n" + message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
