# Regression to the mean: work through it alone

At the end you have: your own guesses next to the results, and one sentence that says what a before-after improvement can and cannot show. You need about 45 minutes with the menu; setting up a free AI comes on top. You can stop after any part and continue another day.

All students and scores are invented. Each made-up student has a skill that never changes. A test score is that skill plus luck on the day. An "experiment" in this guide is one run of that invented world. Points are not percentages: in a world with much luck a score can pass 100.

## Before you start
1. If this is still inside the zip: unpack the whole zip first (right-click > *Extract All* on Windows, double-click on a Mac), best in Documents.
2. Do the task in `tasks/before.docx` (5 minutes, no help). Write your answers on paper. You do a similar one at the end. It is feedback for yourself, not a test.
3. Double-click `START-WINDOWS.cmd` or `START-MAC.command`. It opens this guide and a window with a numbered menu. The first time a page also asks whether the kit may tell us, without your name, what worked and what did not; answer as you like, nothing is sent without your yes. If this computer has the helper program `uv`, the first start may download Python with it; otherwise nothing is installed. The menu is the way without the AI. If your computer warns you: on Windows choose *More info > Run anyway*; on a Mac open *System Settings > Privacy & Security* and choose *Open Anyway*. If it still does not start, go on here: every step has a way without it.
4. To use an AI, see the next section. You can also do everything without it.

## The free AI: get it, open it, change it
It is optional: every step also works without it.
1. **Get it:** OpenCode is free, https://opencode.ai. Its own free models needed no account when we last looked (26 December 2026); such offers change. **Never enter a bank card.** If a page asks for one, close it.
2. **Open it:** start OpenCode, let it open the folder `kit` of this hackathon as its project, choose a free model, and paste a request from this guide. If you cannot find the folder,
   put this in front of your first request: *Work in the folder kit of the hackathon regression-to-the-mean; help me find it.*
3. **It stops, is silent for five minutes, or says that a limit is reached:** press Stop, choose another free model, and write `continue`. Nothing is lost.
4. **Still nothing after ten minutes:** do the step *Without the AI*. It counts the same.

## Part 1: Pick the worst and measure again (12 minutes)
*Serves: O1*

**Finish line:** you have a written guess, the result, and one sentence about the difference.

### Step 1.1: Write down your guess
**Do this:** 200 students take a test. Nobody is taught. A week later all take a similar test. You look only at the 20 who scored lowest the first time, with an average of 42.3 points. Write down the average you expect for the same 20 on the second test.

**You should see:** your own number on paper, before any result.

### Step 1.2: Five students by hand
**Do this:** in the menu choose 1. It asks for another guess, in words: will the average of the five lowest be higher, lower or the same on test 2? Then work out both averages of the
five students yourself (add five numbers, divide by 5) and write them on your paper.

**Without Python:** do the first half of *Without Python* in step 1.3 now (open a copy and sort it), and use the first five rows.

**You should see:** five rows. The first is student S101 with 29 points on test 1 and 32 on test 2.

Your two averages should be 34.6 and 45.2.

Did all five go up? A common wrong answer is "yes, they all improved", because people look at the average only. Four went up and one went down.

### Step 1.3: All 20
**Ask the AI:**
> Read AGENTS.md. My guess for the average of the 20 lowest scorers on the second test is ___ points. Run the experiment "worst" with that guess, show me the line you ran, and explain the result in three sentences. Do not add numbers of your own.

In the meantime, write down what would have to be true for you to say "these students learned something".

**You should see:** the 20 lowest had 42.3 on test 1 and 52.2 on test 2. Everyone had 60.4 and then 59.9. Of the 20, 17 went up, 2 went down and 1 stayed the same.

Another invented class would give another number. This one is typical: over many such classes the 20 lowest rise by about 10 points, usually between 5 and 15.

**Without the AI:** in the menu choose 2 and type the number from your paper.

**Without Python:** make a copy of `kit/data/scores.csv` and open the copy in a spreadsheet. Sort the whole table by `test1`, smallest first. If the spreadsheet asks whether to sort only this
column or the whole table, choose the whole table; otherwise students get the scores of others. Below the first 20 rows let the
spreadsheet work out the average of each column (in Excel: `=AVERAGE(B2:B21)` and `=AVERAGE(C2:C21)`; other languages have their own name for AVERAGE).

**Check yourself:** Why did the 20 move up, if nobody was taught? *Answer first; what we say is at the end of this guide.*

## Part 2: Where does the movement come from? (10 minutes)
*Serves: O1, O2*

**Finish line:** you can finish the sentence "The more luck there is in a score, the ...".

### Step 2.1: The best scorers
**Ask the AI:**
> I guess that the 20 highest scorers on test 1 will ___ (go up, go down or stay) on test 2. Run the experiment "best" with that guess and explain in two sentences.

**You should see:** 79.7 on test 1 and 69.8 on test 2. Of the 20, 18 went down and 2 went up. The highest fall about as far as the lowest rise.

**Without the AI:** in the menu choose 3.

**Without Python:** sort the spreadsheet of step 1.3 by `test1`, largest first, and average the first 20 rows.

### Step 2.2: Change the luck
**Do this:** write four guesses: how far do the 20 lowest move with no luck at all (0), with little luck (4), with the luck of the data file (8), and with much luck (16)?

**Ask the AI:**
> Run the experiment "luck" four times, with luck 0, 4, 8 and 16. Before each run ask me for my guess. Then put the four results in a small table: how far the 20 lowest moved.

**You should see:** with luck 0 the 20 lowest do not move at all. With luck 4 they rise from 46.7 to 49.9, with luck 8 from 42.3 to 52.2, and with luck 16 from 30.6 to 55.6.

When two students tie at the edge of a group, the kit takes the one with the lower number. That matters once here: with luck 4 two students share the 20th place, and with the other one 49.9 would be 49.0.

The 200 students and their skills are the same each time, but the 20 lowest are not the same people. With more luck the lowest scores are lower, and more of what makes them low is bad luck.

**Without the AI:** in the menu choose 4 (luck 0), 5 (luck 4) and 6 (luck 16). You have seen luck 8 already: it is the data file of step 1.3.

**Without Python:** compare your guesses with the numbers above.

**Check yourself:** Is there regression to the mean in a test without any luck? *Answer first; what we say is at the end of this guide.*

## Part 3: A comparison group (10 minutes)
*Serves: O3*

**Finish line:** one sentence that says what the programme's before-after change shows and what it does not show.

### Step 3.1: A programme that does nothing
**Do this:** the 40 lowest scorers are split by lot into two groups of 20: chance decides who goes where. One group gets a "programme" that adds 0 points. Write your guess for that group's change.

**Ask the AI:**
> My guess for the change in the programme group is ___ points. Run the experiment "compare" with effect 0. Then tell me what the change would look like to somebody who had no comparison group.

**You should see:** with the programme the group changes by +8.4, without it by +7.0. The difference is +1.4. One school can be a fluke, so the computer repeats the study in 1000 new invented schools. There the change with the programme alone averages +7.9, although the programme does nothing. The difference from the comparison averages -0.1: that is 0, give or take the luck that is left in 1000 schools.

**Without the AI:** in the menu choose 7.

**Without Python:** compare your guess with the numbers above.

### Step 3.2: A programme that works
**Do this:** guess the difference between the two changes if the programme truly adds 5 points.

**Ask the AI:**
> My guess for the difference is ___ points. Run the experiment "compare" with effect 5. Tell me whether one study of this size would always find the effect, and which line of the output says so.

**You should see:** a change of +13.4 with the programme and +7.0 without. The difference is +6.4. Over 1000 schools it averages +4.9, close to the true 5. In 95 of 100 schools it lies between -1.4 and +11.5, so one school can land far from 5.

Would one study find it? A programme that adds nothing already gives differences between -6.4 and +6.5 by luck. This programme gave more than +6.5, a difference that luck alone rarely gives, in only 289 of the 1000 schools. In the other 711 the difference was one that luck alone gives too, like the +6.4 of this school.
Such a study is unclear evidence. It can still point towards a programme that works, and it never shows that the programme does nothing. A larger study, or several, would tell more.

**Without the AI:** in the menu choose 8. The last two lines of the result say how often one study would find the effect.

**Without Python:** compare your guess with the numbers above.

**Check yourself:** The programme group rose by 13.4 points. How much did the programme add? *Answer first; what we say is at the end of this guide.*

## Where was the AI wrong, and how did you know?
Write down one thing the AI got wrong or missed, and what you opened to find out: the line it ran, the data (`kit/data/scores.csv`) or the code (`kit/world.py`). If you found nothing wrong, write which number you checked and how. Without the AI: which of your guesses was furthest off, and what did you think that was not so?
Then do `tasks/after.docx` and compare both tasks with `answers/tasks-key.docx`. Opening the key earlier spoils the exercise; the choice is yours.

## Your own idea
Pick one, or your own:
- Draw the lots of step 3.1 again: menu 9, or ask the AI for "compare with effect 0, split 2, then split 3". How different can one study look? (Draw 3 is worth a look: the programme still adds nothing.)
- Find an example from sport, health or school where people were picked because they were at their worst. What comparison was missing? Were the people measured the second time all of the first group, or had some dropped out?
- Pick 5 or 100 students instead of 20: menu 10, or ask the AI for "worst with pick 5". Guess first who moves further.
- Try a programme that adds 10 points: ask the AI for "compare with effect 10". How often does one study find it now?
- Change the invented world itself, for example a test that got easier: ask the AI to do it in a copy of `kit/world.py` and to show you what it changed.

## Check yourself: what we say
**Step 1.3.** Why did the 20 move up, if nobody was taught? The usual wrong answer is "they tried harder the second time", because we look for a cause in the students. In this invented world there is no trying: only skill and luck.

**Step 2.2.** Is there regression to the mean in a test without any luck? The usual wrong answer is "yes, extreme scorers always come back", because it sounds like a force that pulls. There is no force: the 20 lowest were chosen partly for bad luck, and luck does not repeat.

**Step 3.2.** The programme group rose by 13.4 points. How much did the programme add? The usual wrong answer is "13.4", because the whole change is credited to the programme. The truth set in this world is 5, and the comparison group shows that most of the rise happens without it.

## If something goes wrong
| You see | Do this |
|---|---|
| The AI stops, or says a limit is reached | Press Stop, choose another free model at the bottom of the window, and write `continue`. Or use *Without the AI* |
| The menu window does not open, or says Python was not found | Follow the lines *Without Python* in each step |
| Your numbers differ from this guide, or the data file cannot be read | In the menu choose 11: it puts the original data file back and keeps the changed one. Still different: unpack the zip again into a new folder and copy your `MY-NOTES.txt` into it |
| You closed the menu | Double-click the start file again. Your notes in `MY-NOTES.txt` are kept, and the menu marks what you have done |
