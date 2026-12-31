"""The route without an AI: pick a number, write your guess, see the result next to it."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rtm  # noqa: E402

# (what the learner reads, the experiment, the question, its name in the notes)
CHOICES = [
    ("Step 1.2: the five lowest scorers", ["five"], "Their average on test 2, compared with test 1: higher, lower or the same?", "five"),
    ("Step 1.3: the 20 lowest scorers", ["worst"], "Their average on test 2, as a number?", "worst"),
    ("Step 2.1: the 20 highest scorers", ["best"], "Will their average go up, down, or stay?", "best"),
    ("Step 2.2: a world with no luck at all (luck 0)", ["luck", "--luck", "0"], "How far will the 20 lowest move?", "luck luck 0"),
    ("Step 2.2: a world with little luck (luck 4)", ["luck", "--luck", "4"], "How far will the 20 lowest move?", "luck luck 4"),
    ("Step 2.2: a world with much luck (luck 16)", ["luck", "--luck", "16"], "How far will the 20 lowest move?", "luck luck 16"),
    ("Step 3.1: a comparison group, programme does nothing", ["compare", "--effect", "0"], "What change will the programme group show?", "compare effect 0, split 1"),
    ("Step 3.2: a comparison group, programme adds 5 points", ["compare", "--effect", "5"], "What difference between the two groups?", "compare effect 5, split 1"),
    ("Your own idea: draw the lots of step 3.1 again", ["compare", "--effect", "0", "--split"], "What difference between the two groups?", ""),
    ("Your own idea: pick another number of lowest scorers", ["worst", "--pick"], "Will they move further than the 20, or less far?", ""),
    ("Put the original data file back", None, "", ""),
]
ASK = {"--split": ("Which draw? Type 2, 3 or another number (1 was the one of step 3.1): ", 2, 10**6),
       "--pick": ("How many students, from 2 to 100? (Step 1.3 had 20.) ", 2, 100)}


def number(question, low, high):
    """A whole number between low and high; asks again until it is one."""
    while True:
        said = input(question).strip()
        if said.isdecimal() and len(said) < 9 and low <= int(said) <= high:
            return int(said)
        print(f"Please type a whole number from {low} to {high}.")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    while True:
        seen = rtm.done()
        print("\nRegression to the mean: choose a number, or 0 to close. Your results are kept in MY-NOTES.txt.")
        for i, (label, _, _, name) in enumerate(CHOICES, 1):
            print(f" {i:>2}  {label}{'  (done)' if name in seen else ''}")
        try:
            n = input("Number: ").strip()
            if n == "0":
                return 0
            if not n.isdecimal() or len(n) > 3 or not 1 <= int(n) <= len(CHOICES):
                print("That is not one of the numbers.")
                continue
            _, args, question, _ = CHOICES[int(n) - 1]
            if args is None:
                print("\n" + rtm.restore())
                continue
            args = args + [str(number(*ASK[args[-1]]))] if args[-1] in ASK else args
            guess = input(f"Your guess first. {question}\nGuess (Enter without a guess skips it; then you have nothing to compare the result with): ").strip() or "skip"
        except (EOFError, KeyboardInterrupt):
            return 0
        except OSError:
            print(rtm.LOCKED)
            continue
        print()
        try:
            rtm.main(args + ["--guess=" + guess])
        except KeyboardInterrupt:
            print("Stopped.")


if __name__ == "__main__":
    sys.exit(main())
