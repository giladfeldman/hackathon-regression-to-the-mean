"""The kit's own tests: the lesson holds in the data, and every number a learner reads comes from the code."""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
TRY = Path(os.environ.get("HACKATHON_ROOT") or ROOT)      # the unpacked zip, when a workflow tests that
sys.dont_write_bytecode = True
sys.path[:0] = [str(TRY / "kit"), str(ROOT / "tools")]
import menu  # noqa: E402
import rtm  # noqa: E402
import world  # noqa: E402
import make_data  # noqa: E402  (last: it would put the source folder first)

NOWIN = 0x08000000 if os.name == "nt" else 0


def read(f):
    return (ROOT / f).read_text(encoding="utf-8")


def rtm_done(folder):
    """The runs that the notes in this folder hold."""
    return re.findall(r"^--- (\w+) \(", (folder / "MY-NOTES.txt").read_text(encoding="utf-8"), re.M)


def output(*args):
    """What the learner sees, without touching anybody's notes."""
    old, rtm.NOTES = rtm.NOTES, Path(tempfile.gettempdir()) / "rtm-test-notes.txt"
    try:
        with redirect_stdout(io.StringIO()) as out:
            rtm.sys.stdout.reconfigure = lambda **k: None
            rtm.main(list(args) + ["--guess", "skip"])
        return out.getvalue()
    finally:
        rtm.NOTES.unlink(missing_ok=True)
        rtm.NOTES = old


class Lesson(unittest.TestCase):
    def test_the_tested_kit_is_the_one_asked_for(self):
        self.assertTrue(Path(rtm.__file__).samefile(TRY / "kit/rtm.py"))

    def test_data_file_is_what_the_code_makes(self):
        self.assertEqual(rtm.load(), world.make())

    def test_nothing_happens_between_the_tests(self):
        gains = [mean(r[2] - r[1] for r in world.make(seed=s)) for s in range(200)]
        self.assertAlmostEqual(mean(gains), 0, delta=.3)

    def test_extremes_move_to_the_middle_only_when_there_is_luck(self):
        for seed in range(100):
            rows = world.make(seed=seed)
            low, high = world.summary(rows, world.lowest(rows, 20)), world.summary(rows, world.highest(rows, 20))
            self.assertGreater(low["test2"], low["test1"])
            self.assertLess(high["test2"], high["test1"])
            still = world.make(seed=seed, luck_sd=0)
            s = world.summary(still, world.lowest(still, 20))
            self.assertEqual(s["test1"], s["test2"])

    def test_the_comparison_group_finds_the_true_effect(self):
        for effect in (0, 5):
            gains, differences = world.many_studies(effect)
            self.assertAlmostEqual(mean(differences), effect, delta=.5)
            self.assertGreater(mean(gains), effect + 5)


class Typical(unittest.TestCase):
    """The class that every number in the guide comes from must not mislead by its own luck."""
    def test_the_extremes_move_about_as_far_as_in_other_classes(self):
        def moves(rows):
            return [mean(b - a for _, a, b in pick(rows, 20)) for pick in (world.lowest, world.highest)]
        many = [moves(world.make(seed=50_000 + 2 * s)) for s in range(1000)]
        for mine, others in zip(moves(world.make()), zip(*many)):
            self.assertLess(abs(mine - mean(others)), .7)

    def test_who_is_picked_does_not_hang_on_a_tie(self):
        rows = world.make()
        for picker, i in ((world.lowest, 5), (world.lowest, 20), (world.highest, 20), (world.lowest, 40)):
            order = picker(rows, 200)
            self.assertNotEqual(order[i - 1][1], order[i][1], (picker.__name__, i))

    def test_the_guide_names_every_tie_that_changes_a_number(self):
        for luck in (0, 4, 8, 16):
            rows = world.make(luck_sd=luck)
            order = world.lowest(rows, 200)
            shown = mean(r[2] for r in order[:20])
            tied = [r for r in order if r[1] == order[19][1]]
            least = (sum(r[2] for r in order[:20] if r not in tied) + sum(sorted(r[2] for r in tied)[:sum(r in tied for r in order[:20])])) / 20
            if world.one(shown) != world.one(least):
                self.assertIn(f"{world.one(shown)} would be {world.one(least)}", read("LEARN.md"), luck)

    def test_halves_are_rounded_as_on_paper(self):
        self.assertEqual([world.one(x) for x in (3.25, 6.45, 69.75, -.85, -.04, 0)], ["3.3", "6.5", "69.8", "-0.9", "0.0", "0.0"])
        self.assertEqual([world.one(x, True) for x in (3.25, -.85, 0)], ["+3.3", "-0.9", "+0.0"])


class Numbers(unittest.TestCase):
    def test_the_guide_shows_what_the_code_prints(self):
        guide = read("LEARN.md")
        worst, best = output("worst"), output("best")
        for n in ("42.3", "52.2", "60.4", "59.9", "17 went up, 2 went down, 1 stayed"):
            self.assertIn(n, worst)
        for text in ("42.3 on test 1 and 52.2 on test 2", "60.4 and then 59.9", "17 went up, 2 went down and 1 stayed the same"):
            self.assertIn(text, guide)
        self.assertIn("79.7   test 2 average 69.8", best)
        self.assertIn("2 went up, 18 went down", best)
        self.assertIn("79.7 on test 1 and 69.8 on test 2", guide)
        for luck, said in ((4, "luck 4 they rise from 46.7 to 49.9"), (8, "with luck 8 from 42.3 to 52.2"), (16, "with luck 16 from 30.6 to 55.6")):
            a, b = re.findall(r"from (\d+\.\d) to (\d+\.\d)", said)[0]
            self.assertIn(f"test 1 average {a}   test 2 average {b}", output("luck", "--luck", str(luck)))
            self.assertIn(said, guide)
        zero, five = output("compare", "--effect", "0"), output("compare", "--effect", "5")
        for n in ("change +8.4", "change +7.0", "two changes: +1.4", "average +7.9", "average -0.1", "-6.4 and +6.5"):
            self.assertIn(n, zero)
        for n in ("change +13.4", "two changes: +6.4", "average +4.9", "-1.4 and +11.5"):
            self.assertIn(n, five)
        for text in ("changes by +8.4, without it by +7.0", "averages +7.9", "averages -0.1", "+13.4 with the programme", "between -1.4 and +11.5"):
            self.assertIn(text, guide)

    def test_five_by_hand(self):
        rows = world.lowest(rtm.load(), 5)
        self.assertEqual((mean(r[1] for r in rows), mean(r[2] for r in rows)), (34.6, 45.2))
        self.assertIn("test 1 average 34.6, test 2 average 45.2", read("answers/tasks-key.md"))
        self.assertEqual(rows[0], ("S101", 29, 32))
        self.assertEqual(sum(r[2] < r[1] for r in rows), 1)

    def test_the_two_tasks_show_the_simulated_numbers(self):
        for name, numbers in make_data.task_numbers().items():
            text = read(f"tasks/{name}.md")
            self.assertIn("averaged {picked1} points".format(**numbers) if name == "after" else "averaged {picked1} points, after it {picked2}".format(**numbers), text)
            self.assertIn("from {prog1} to {prog2} points".format(**numbers), text)
            self.assertIn("from {ctrl1} to {ctrl2}".format(**numbers), text)
            key = read("answers/tasks-key.md")
            diff = (numbers["prog2"] - numbers["prog1"]) - (numbers["ctrl2"] - numbers["ctrl1"])
            self.assertIn(f"({numbers['prog2'] - numbers['prog1']:+d} against {numbers['ctrl2'] - numbers['ctrl1']:+d}, a difference of {diff})", key)
            self.assertEqual(numbers["by_luck"], 1)      # "came up once"
            self.assertRegex(text, r"another\s+1000 times, on the computer: a difference this large, in either direction, came up once")
        self.assertIn("a week later they averaged {picked2}".format(**make_data.task_numbers()["after"]), read("tasks/after.md"))

    def test_slides_show_the_data(self):
        rows = rtm.load()
        s = world.summary(rows, world.lowest(rows, 20))
        self.assertEqual(json.loads(read("slides/means.json"))[0]["values"], [float(world.one(s["test1"])), float(world.one(s["test2"]))])
        self.assertEqual(json.loads(read("slides/luck.json"))[0]["values"], list(make_data.moves().values()))
        deck = read("slides/deck.yaml")
        for n in (world.one(s["test1"]), world.one(s["test2"]), world.one(s["test2"] - s["test1"], True), "+7.9", "-0.1", "-6.4 and +6.5"):
            self.assertIn(n, deck)


class Texts(unittest.TestCase):
    def test_own_idea_numbers_stand_in_the_key(self):
        key = read("answers/tasks-key.md")
        for pick in (5, 100):
            a, b = re.search(r"lowest on test 1:  test 1 average (\S+)   test 2 average (\S+)", output("worst", "--pick", str(pick))).groups()
            self.assertIn(f"| own idea, {pick} lowest | {a}, then {b} |", key)
        for lot in (2, 3):
            out = output("compare", "--effect", "0", "--split", str(lot))
            a, b = re.findall(r"change ([+-][\d.]+)\n", out)
            d = re.search(r"two changes: (\S+)", out)[1]
            self.assertIn(f"| own idea, split {lot} | changes {a} and {b}, difference {d} |", key)

    def test_how_often_one_study_finds_the_effect(self):
        out = output("compare", "--effect", "5")
        self.assertIn("between -6.4 and +6.5 in 95 of 100", out)
        self.assertIn("more than +6.5 in 289 of the 1000", out)
        self.assertIn("in only 289 of the 1000 schools. In the other 711", read("LEARN.md"))
        self.assertIn("only 289 of 1000 schools", re.sub(r"\s+", " ", read("slides/deck.yaml")))

    def test_every_row_of_the_key_is_what_the_code_gives(self):
        key = read("answers/tasks-key.md")
        def averages(*args):
            return "{}, then {} |".format(*re.search(r"(?:lowest|highest) on test 1:  test 1 average (\S+)   test 2 average (\S+)", output(*args)).groups())
        self.assertIn("| 1.3, 20 lowest | " + averages("worst"), key)
        self.assertIn("| 2.1, 20 highest | " + averages("best"), key)
        for n in (0, 4, 8, 16):
            self.assertIn(f"| 2.2, luck {n} | " + averages("luck", "--luck", str(n)), key)
        for step, effect in (("3.1", 0), ("3.2", 5)):
            out = output("compare", "--effect", str(effect))
            a, b = re.findall(r"change ([+-][\d.]+)\n", out)
            d = re.search(r"two changes: (\S+)", out)[1]
            self.assertIn(f"| {step}, effect {effect} | changes {a} and {b}, difference {d}", key)
            self.assertIn(f"The difference is {d}", read("LEARN.md"))
        self.assertIn("in 289 of 1000 schools", key)

    def test_every_step_with_the_menu_has_a_way_without_python(self):
        for part in re.split(r"\n### Step ", read("LEARN.md"))[1:]:
            if "in the menu choose" in part.split("\n## ")[0]:
                self.assertIn("**Without Python:**", part, part[:30])

    def test_menu_numbers_in_the_guide_are_the_right_steps(self):
        guide = read("LEARN.md")
        for part in re.split(r"\n### Step ", guide)[1:]:
            for n in re.findall(r"in the menu choose (\d+)", part.split("\n## ")[0]):
                self.assertIn(f"Step {part[:3]}", menu.CHOICES[int(n) - 1][0])
        self.assertIn("draw the lots of step 3.1 again", menu.CHOICES[8][0])
        self.assertIn("another number of lowest", menu.CHOICES[9][0])
        self.assertIn("original data file back", menu.CHOICES[10][0])

    def test_the_lesson_plan_adds_up_and_matches_the_slides(self):
        rows = [(int(a), int(b), c) for a, b, c in re.findall(r"^\| (\d+)-(\d+) \| slides? (\d+(?:-\d+)?)", read("TEACH.md"), re.M)]
        times = [int(t) for t in re.findall(r"^    time: (\d+) min", read("slides/deck.yaml"), re.M)]
        at, slide = 0, 1
        for a, b, s in rows:
            first, last = (int(x) for x in (s.split("-") * 2)[:2])
            self.assertEqual((a, first), (at, slide))
            self.assertEqual(b - a, sum(times[first - 1:last]))
            at, slide = b, last + 1
        self.assertEqual(slide - 1, len(times))
        self.assertIn(f"{at} minutes. The slides", read("TEACH.md"))


class Kit(unittest.TestCase):
    def run_kit(self, folder, script, *args, typed=""):
        return subprocess.run([sys.executable, str(folder / "kit" / script), *args], input=typed, capture_output=True, text=True,
                              encoding="utf-8", timeout=120, creationflags=NOWIN)

    def test_menu_saves_the_guess_and_keeps_old_notes(self):
        with tempfile.TemporaryDirectory(prefix="rtm test ") as t:
            folder = Path(t)
            shutil.copytree(TRY / "kit", folder / "kit")
            (folder / "MY-NOTES.txt").write_text("my own line\n", encoding="utf-8")
            p = self.run_kit(folder, "menu.py", typed="nonsense\n2\n41\n0\n")
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn("That is not one of the numbers", p.stdout)
            self.assertIn("Your guess: 41", p.stdout)
            notes = (folder / "MY-NOTES.txt").read_text(encoding="utf-8")
            self.assertTrue(notes.startswith("my own line\n"))
            self.assertIn("My guess first: 41", notes)
            self.run_kit(folder, "rtm.py", "five", "--guess", "up\n--- best (2026-01-01)")
            self.assertNotIn("best", rtm_done(folder))
            self.run_kit(folder, "menu.py", typed="3\n\n0\n")
            self.assertIn("No guess written: skip", (folder / "MY-NOTES.txt").read_text(encoding="utf-8"))

    def test_every_menu_entry_runs_and_closed_input_ends_it(self):
        with tempfile.TemporaryDirectory() as t:
            folder = Path(t)
            shutil.copytree(TRY / "kit", folder / "kit")
            p = self.run_kit(folder, "menu.py", typed="".join(f"{n}\n\n" for n in range(1, 9)) + "9\nx\n2\n\n10\n500\n5\n\n11\n²\n")
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertEqual((folder / "MY-NOTES.txt").read_text(encoding="utf-8").count("\n--- "), 10)
            self.assertIn("The 5 lowest", p.stdout)
            self.assertIn("is the original one already", p.stdout)
            self.assertEqual(p.stdout.count("scorers  (done)") > 0, True)

    def test_damaged_data_never_passes_as_the_real_result(self):
        good = read("kit/data/scores.csv")
        faults = {"missing": None, "empty": "", "header only": "student,test1,test2\n", "renamed column": good.replace("test1", "first"),
                  "empty cell": good.replace("S005,", "S005,,", 1).replace(",,", ",,", 1), "semicolons": good.replace(",", ";"),
                  "half": "\n".join(good.splitlines()[:101][:50]) + "\n"}
        with tempfile.TemporaryDirectory() as t:
            folder = Path(t)
            shutil.copytree(TRY / "kit", folder / "kit")
            data = folder / "kit/data/scores.csv"
            for name, text in faults.items():
                data.unlink(missing_ok=True)
                if text is not None:
                    data.write_text(text, encoding="utf-8")
                for what in ("five", "worst", "best", "compare"):
                    p = self.run_kit(folder, "rtm.py", what, "--guess", "skip", *(["--effect", "0"] if what == "compare" else []))
                    self.assertEqual((p.returncode, p.stderr), (1, ""), (name, what))
                    self.assertIn("rtm.py restore", p.stdout)
                    self.assertNotIn("average", p.stdout)
            data.write_text(good.replace("S003,", "S003,9", 1), encoding="utf-8")       # one wrong number: it runs, and says so
            self.assertIn("NOTE: kit/data/scores.csv is not the file", self.run_kit(folder, "rtm.py", "worst", "--guess", "skip").stdout)
            self.assertIn("scores-changed-1.csv", self.run_kit(folder, "rtm.py", "restore").stdout)
            self.assertEqual(data.read_text(encoding="utf-8"), good)
            self.assertIn("nothing was changed", self.run_kit(folder, "rtm.py", "restore").stdout)
            self.assertFalse((data.parent / "scores-changed-2.csv").exists())
            self.assertNotIn("NOTE", self.run_kit(folder, "rtm.py", "worst", "--guess", "skip").stdout)

    def test_options_that_do_nothing_are_refused(self):
        for args in (["worst", "--luck", "0"], ["compare", "--luck", "0", "--effect", "0"], ["five", "--effect", "5"], ["five", "--pick", "3"],
                     ["luck"], ["compare"], ["compare", "--effect", "0", "--split", "0"], ["worst", "--pick", "1"]):
            p = self.run_kit(TRY, "rtm.py", *args, "--guess", "skip")
            self.assertEqual((p.returncode, p.stdout), (2, ""), args)

    def test_notes_in_another_format_or_locked_are_left_alone(self):
        with tempfile.TemporaryDirectory() as t:
            folder = Path(t)
            shutil.copytree(TRY / "kit", folder / "kit")
            notes, before = folder / "MY-NOTES.txt", "meine Notizen\n".encode("utf-16")
            notes.write_bytes(before)
            p = self.run_kit(folder, "menu.py", typed="2\n41\n0\n")
            self.assertIn("added to MY-NOTES-2.txt", p.stdout)
            self.assertIn("20 lowest scorers  (done)", p.stdout)
            self.assertEqual(notes.read_bytes(), before)
            old = "\n--- best (2026-01-01)\nMy guess first: up\n"
            for how in ("utf-16", "cp1252"):
                notes.write_bytes(("é" + old).encode(how))
                (folder / "MY-NOTES-2.txt").unlink(missing_ok=True)
                self.run_kit(folder, "menu.py", typed="3\ndown\n0\n")
                self.assertIn("already seen a result of this step): down", (folder / "MY-NOTES-2.txt").read_text(encoding="utf-8"))
            notes.write_text("mine\n", encoding="utf-8")
            notes.chmod(0o444)
            try:
                self.assertIn("added to MY-NOTES-2.txt", self.run_kit(folder, "menu.py", typed="3\nup\n0\n").stdout)
            finally:
                notes.chmod(0o644)

    def test_a_second_guess_is_not_called_the_first(self):
        with tempfile.TemporaryDirectory() as t:
            folder = Path(t)
            shutil.copytree(TRY / "kit", folder / "kit")
            self.run_kit(folder, "menu.py", typed="2\n41\n2\n45\n0\n")
            notes = (folder / "MY-NOTES.txt").read_text(encoding="utf-8")
            self.assertIn("My guess first: 41", notes)
            self.assertIn("already seen a result of this step): 45", notes)

    def test_no_result_without_a_guess(self):
        p = self.run_kit(TRY, "rtm.py", "worst")
        self.assertNotEqual(p.returncode, 0)
        self.assertNotIn("test 2 average", p.stdout)


if __name__ == "__main__":
    unittest.main()
