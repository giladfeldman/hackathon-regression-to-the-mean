# Regression to the mean: teach it

## Prepare
A week before: do it once yourself with `LEARN.docx`; send learners the zip and ask them to open the start file at home. Whoever has no Python sees a message:
these learners work with a neighbour, or follow the lines *Without Python* in the guide.
The morning itself: open the start file on the classroom network and choose 1 in the menu; a table of five students shows that everything works.
Decide who works alone and who in pairs. Print `tasks/before.docx` and `tasks/after.docx`. Open `slides/deck.pptx`.

## Minute plan
50 minutes. The slides stand in the order of the plan.

| Minutes | What | Checkpoint | If late |
|---|---|---|---|
| 0-6 | slide 1, `tasks/before`, silent | the paper is filled in | hand it out the day before |
| 6-11 | slides 2-5: did the help work, goals, your guess, how to ask the AI | everyone has a number on paper | skip slide 3 |
| 11-19 | slide 6: Part 1 | the 20 lowest: 42.3, then 52.2 | show step 1.2 yourself |
| 19-24 | slides 7-9: the result, skill and luck, the vote | "with no luck, nobody moves" | skip the vote |
| 24-31 | slides 10-11: Part 2, more luck | the more luck, the more movement | show slide 11 only |
| 31-41 | slides 12-13: Part 3, the comparison | a programme with no effect still "raises" scores | do only step 3.1 |
| 41-50 | slide 14: `tasks/after`, reflection | one sentence on the AI, or on their own worst guess | reflection as homework |

## When the AI or the network fails
A whole class shares one internet address, so a free AI can stop for everyone at once. Switch to another free service, or let
learners use *Without the AI* in each step: the menu from the start file needs no internet once it has started on that computer (the first start may download Python). More than 10 minutes stuck: go on without it.

## Answers
Everything is in `answers/`, and learners have it too. The key holds both short tasks, the numbers of every step and the usual wrong beliefs.
The class in the kit was chosen because it is typical: its lowest rise and its highest fall about as far as the average of many invented classes (about 10 points). Another class would give other numbers.
The wrong belief to listen for: "they improved, so the help worked", and its cousin "praise makes people worse, blame makes them better":
Tversky and Kahneman describe flight instructors who believed this (1974, *Science*, 185, 1124-1131, https://doi.org/10.1126/science.185.4157.1124).

## Assessment
Points for reasons and for checks that were written down, not for finding everything.
- **The two short tasks:** up to 5 points each, never below 0, scored with `answers/tasks-key.docx`. The key names the one wrong reason that costs a point.
- **The reflection:** 1 point for one thing the AI got wrong, or one number that was checked, 1 point for how it was checked. "I found no error in the AI here,
  and I checked this number" earns both when it is true.
- **Nothing handed in** is written down as missing, not as 0.

Learners hand in the two papers, or their `MY-NOTES.txt`. The key is in their zip too, so use the points as feedback, not as a grade;
the tasks are too short to compare people or classes.

## Use it again
Unpack the zip into a new folder. Or delete `MY-NOTES.txt` (and `MY-NOTES-2.txt`, if it is there) in the old one and choose 11 in the menu, which puts the original data back.

## Make it shorter or change it
40 minutes: show slide 11 instead of letting them do Part 2 (saves 6), and leave out step 3.2 (saves 4). Then nobody has run a programme that works: say so.
Longer: let pairs write a before-after claim from their own field and swap them.
To change the class or the test, get the whole project from its web page (the zip leaves out what only builders need), edit the numbers at the top of `kit/world.py`,
and ask an AI to remake the data, run the tests, and update every number in the guide, slides and key: the tests show which ones.

## Five questions after class
Your answers improve the next version. Please open an issue with them; name no learners.
1. Where did learners get stuck, and what did the screen say?
2. Which step took much longer or shorter than planned?
3. What did they misunderstand?
4. What did you skip or change?
5. What would you do differently next time?
