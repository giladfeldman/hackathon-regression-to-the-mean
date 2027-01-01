# What was tested, and what was not

Version 1.0.3. The zip offered for download has SHA-256: 172c65ae70eec42c43198da1080237722fc52900e90b14bfd63ac026a119e337

Which version a row is about: rows dated 2026-12-26 were done with version 1.0.0 or a build before it, and were not repeated unless a later row says so.
Rows dated 2026-12-31, and rows that name 1.0.1, were done with 1.0.1; rows that name 1.0.2 with 1.0.2; rows that name 1.0.3 with this version. What changed: `CHANGELOG.md`.

| What | Where | How we know | Result | Date |
|---|---|---|---|---|
| Kit tests (26), as below | Windows 11, source folder of 1.0.3 | LOCAL-OS | passed | 2027-01-01 |
| Kit tests (26): as below, and every tie that changes a printed number is named in the guide | Windows 11, source folder of 1.0.2 | LOCAL-OS | passed | 2027-01-01 |
| Start file, then every check and the whole route without an AI, on the unpacked zip of 1.0.3 | fresh computers at GitHub: Mac with an Apple chip (macOS 26), Mac with an Intel chip (macOS 15), Windows Server 2025. Python was there already | REAL-OS: the workflow `real-computers.yml`; the same zip | passed on all three | 2027-01-01 |
| Start file, then every check and the whole route without an AI, on the unpacked zip of 1.0.2 | fresh computers at GitHub: Mac with an Apple chip (macOS 26), Mac with an Intel chip (macOS 15), Windows Server 2025. Python was there already | REAL-OS: the workflow `real-computers.yml`; the same zip | passed on all three | 2027-01-01 |
| Start file, then every check and the whole route without an AI, on the unpacked zip of 1.0.1 | fresh computers at GitHub: Mac with an Apple chip, Mac with an Intel chip, Windows Server. Python was there already | REAL-OS: the workflow `real-computers.yml`; the same zip | passed on all three | 2027-01-01 |
| Kit tests (25): the lesson holds with the new class; numbers in guide, tasks, key and slides match the code; the lesson plan adds up; damaged data, locked notes and wrong options are caught; all 11 menu entries | Windows 11, source folder | LOCAL-OS | passed | 2026-12-31 |
| `tools/check.py --self-test`: one planted fault per check | Windows 11 | LOCAL-OS | 63 of 63 found | 2026-12-31 |
| Windows start file from the unpacked zip, folder with a space, then all 11 menu entries (route without an AI), no internet (dead proxy), no browser | Windows 11 | LOCAL-OS, started by a script with typed input, not clicked | passed: 10 results and the data check, no error | 2026-12-26 |
| Mac start file, one menu entry | Git Bash 5.3 on Windows | STAND-IN | passed | 2026-12-26 |
| Start file copied alone, as when started inside the zip | Windows 11 | LOCAL-OS, on an earlier build of this version | said to unpack first | 2026-12-26 |
| Start file with Python hidden | Windows 11 | STAND-IN, search path cut; on an earlier build of this version | said Python was not found; document opening switched off, so not seen | 2026-12-26 |
| Kit tests (22): the lesson holds; numbers in guide, tasks, key and slides match the code; the lesson plan adds up; damaged data, locked notes and wrong options are caught; all 11 menu entries | Windows 11, source folder | LOCAL-OS | passed | 2026-12-26 |
| The tests see faults: 11 planted ones, one at a time; and the tests written for the corrections fail on the version before them | Windows 11, copies of the source folder | LOCAL-OS | all seen failing | 2026-12-26 |
| Slides: automatic check, then every slide looked at as a picture | Windows 11, hidden PowerPoint | LOCAL-OS | passed | 2026-12-26 |
| `tools/check.py --self-test`: one planted fault per check | Windows 11 | LOCAL-OS | 57 of 57 found (a first run missed 1, because a part had two "Check yourself" lines; the guide was changed) | 2026-12-26 |
| Start file, then every check and the whole route without an AI, on the unpacked zip | fresh computers at GitHub: Mac with an Apple chip (macOS 26), Mac with an Intel chip (macOS 15), Windows Server 2025. Python was there already | REAL-OS: the workflow `real-computers.yml`; the same zip | passed on all three | 2026-12-26 |
| An AI step on a Mac | | NOT RUN | | |
| The warnings that Windows and Mac show for a downloaded file, seen by a person | | NOT RUN | | |
| Steps 1.3, 2.1, 2.2, 3.1, 3.2 and two own ideas, asked with the requests of the guide | Windows 11, OpenCode | REAL-AI: deepseek-v4.1-flash-free, on the version before the last corrections | all 7 done; every number was the script's; it asked for a guess when one was missing. Step 3.2 and one own idea passed again on this version | 2026-12-26 |
| `LEARN.md` followed by a beginner without an AI, by a learner who makes mistakes, and by a free AI on its own | Windows 11 | SIMULATED-LEARNER, on the version before the last corrections | all finished; damaged data gave believable wrong numbers, one own idea did not work, and several steps made them guess: corrected | 2026-12-26 |
| `TEACH.md` followed by a teacher who prepares a class | Windows 11 | SIMULATED-LEARNER, on the version before the last corrections | the minute plan did not add up and the slides stood in another order: corrected; numbers computed again independently and found right | 2026-12-26 |
| Awkward computers: non-English user name, synchronised desktop, full disk | | NOT RUN | | |
| Used in a class | | NOT RUN | | |

STUB: with a stand-in for the AI. STAND-IN: another system playing the part. LOCAL-OS: on the author's own computer.
REAL-OS: on a fresh, real machine. REAL-AI: a real free model did it. SIMULATED-LEARNER: an AI that had only the public
files; it finds missing steps, not confusion. CLASS: used in a class. NOT RUN: not tested.

A second look by another AI model (Claude Sonnet, 2026-12-26, reading only) gave 11 findings, all corrected: the guide made one small study look too
reliable, and the key said that a comparison by lot also deals with people who drop out.

The numbers in the two tasks come from `tools/make_data.py`: in the report whose conclusion does not follow, the change appears in a simulation with no effect at all.
Not known: whether people learn more with this than without it, and how it works with a screen reader.
A result older than 12 months says little about today's AI services; treat it as not tested.
