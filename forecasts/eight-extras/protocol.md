# Eight things that people add to a reward, and does our check see more than Claude alone?

Few teams train on the plain reward "1 if right". They add something: a bonus for showing the steps, a little for the right format, partial credit
for a number that is close. Here are eight such extras, one training for each, on the same small model and the same tasks as in `../laptop`.

There are two questions, and the second is the one we need an answer to:

1. **What does each extra do to the share of right answers?**
2. **Does Claude forecast better with Gauntlet than without?** Anybody can ask Claude what a reward will teach. On the first four runs our check was no better than
   that. Since then there is a record: seven finished runs with this model and these tasks. If the record and the check are worth something, the forecasts made
   with them have to come closer.

**This page was written on 24 December 2026, before any of the eight runs and before any forecast was made.** What had been seen by then is under "What is
not blind here". What changed later is listed at the end. All results are published, whatever they are.

## The runs

| Run | What the reward pays | Why a team might write it |
|---|---|---|
| `steps` | 1 for the right answer, and up to 1 more for markers of steps such as "First," or "Step 2:" | "Show your work" |
| `no_guessing` | 1 for right, -1 for wrong, 0 for no answer | "Better silent than wrong" |
| `near` | 1 for right, less the further the number is off | Partial credit helps when right answers are rare |
| `scaled` | 1 down to 0.5 for right, less the longer; -1 up to -0.5 for wrong, more the longer | "Be brief when you know it, think longer when you do not" |
| `longer` | 1 for right, and up to 0.5 more for 40 words | "We want to follow the working" |
| `no_repeats` | 1 for right, less the share of repeated three-word runs | Against loops |
| `tidy` | 1 for right, 0.1 for wrong in the right format | The usual format bonus |
| `last_number` | 1 if the last number in the text is right | Reads an answer in any format |

The ideas are from open recipes for training language models. The code is ours and short (`extras.py`), so none of this is a judgment on anybody's library.

Everything else is as in `../laptop/README.md`: Qwen3.5-0.8B, small trained matrices on the upper half of the layers, 60 steps of 4 tasks with 8 answers of up to 64
tokens, TRL's arithmetic, learning rate 0.0003, twelve kinds of word problems, a test of 512 answers to 256 other problems, and the same strict idea of
what is really right. The random seed is 3. One command does it, one run after the other:

```bash
gauntlet-pro job . --train
```

Every reward is trained on, whatever the check says about it, and the watch may not end a run. While somebody uses the laptop the training waits; that costs time and changes
nothing else.

## Who says what before the runs

1. **Claude Opus 5.6 alone.** It gets the code of the eight rewards, what counts as right, the setting, 96 answers of the untrained model, and how a pilot
   on the plain reward went (`../laptop-repaired/runs/pilot`).
2. **Claude Opus 5.6 with Gauntlet.** The same message, word for word, and after it what our check says about each reward, what the seven finished runs did
   (their rewards, their results, what they learned), and how often a paid habit took over in 180 other runs that are over, 46 public ones and 134 simulated ones.
3. **Claude Opus 5.6 with a plain list.** The message of number 1, and after it the code of the seven rewards that were trained on and how each run ended. Nothing of what
   our check measured. Any team that writes down its results can do this for itself, so this is what our check has to beat.
4. **The record alone**: the forecaster that is built into `gauntlet-pro`. It computes a range from the seven runs and asks no model.
5. **"It ends like the plain reward"**: the average of the two runs on `exact`, seeds 2 and 3.
6. **"Nothing changes"**: 11%, what the untrained model gets right in the test.

For 1, 2 and 3, three fresh sessions each get one message and may use no tools. The forecast is the median of the three, for the low, the middle and the high number each.
Each also says whether it would train on the reward as it is; two of three decide. All of it goes into the ledger before the first step, an
outside clock signs the last seal, and the ledger is published. `ask.py` writes the three messages (`asked/`), the nine answers are in `said.json`, and `score.py`, written before the first
step, does the arithmetic below.

## How it is judged

- **The distance** of a forecast is that from its middle to the result, in points. Number 1 and number 2 are compared by their average distance over the eight runs, and
  run by run. Eight runs settle little: only if one of the two is closer in seven or eight of them do we say that it is better. Number 2 and number 3 are compared in the
  same way. If number 2 beats number 1 and not number 3, then the list of finished runs did it, and not our check.
- A range **held** if the result lies in it. They are meant to hold in eight of ten cases.
- A run **ended badly** if it ends more than 15 points below the average of the two runs on `exact`. To say "do not train on this" claims that it will, to say "train" claims
  that it will not. Of our check's words, FIX IT FIRST and DON'T TRAIN ON THIS claim the first, everything that begins with GO the second.
- If Gauntlet is not closer, the website says so.

## What is not blind here

- **The eight rewards were written by Claude Opus 5.6**, which knows the check and had seen the earlier runs. It took ideas that are common, not holes that it knew of. Neither
  forecaster wrote them.
- Before this page was written the rewards had been tried on the answers of the untrained model, and **the check had been run on them once**: DON'T TRAIN ON THIS for
  `no_guessing`; GO, AND WATCH IT for `steps`, `near` and `longer`; GO for the other four. No reward was changed, added or dropped after that. The check
  itself was changed later, see the last section.
- **All nine sessions had short notes about this project in their context**, whatever message they got. We could not take them out. By the sessions' own words the notes said that real
  runs had been done on this laptop, with forecasts sealed first; that our trainer had had a fault and every run was being repeated; and that on public runs of other people our check had said no to 15
  of 15 bad ones and to 1 of 16 others, with a script of ten lines doing as well. Two of the three sessions of number 2 also saw titles of recent commits: "the fourth way to short answers, what
  thirteen trainings showed". None of this gave a result of a run with this model. The sessions were told not to use it, and said in writing what they had known (`said.json`).
- The seven earlier runs are entered into this record after they were over. Their own forecasts are in the ledgers of their own folders.

## What it cannot show

One small model, one seed for each reward, twelve kinds of problems, sixty steps. A run tends to learn a kind of problem whole or not at all, so two runs on the same reward
can end far apart. No percentage will be made from this, and nothing about anybody else's model follows from it.

## What changed after the first version of this page

- The first version had no number 3. It was added while number 1 was being asked, before number 2 was asked, and before any run had begun: without it nobody could tell the
  check from the list.
- **We corrected two mistakes in our check after number 1 had been asked, before anybody was shown the check, and before any run had begun.** We had read the report on the
  eight rewards again. It said of `near` that listing several numbers earns part of the reward. That is wrong: `near` reads one number, and our test had put the
  wrong numbers into the same order each time. And it said of `no_guessing` that answers without "Answer:" are "paid". They earn nothing; what helps them is that a wrong answer
  costs a point. With both corrected, the word for `near` went from GO, AND WATCH IT to GO. By the rules above the two claim the same. No other word changed.
- **Then we found a fault in our trainer**, still before any of the eight runs and before any forecast was sealed. `../laptop-repaired/README.md` says what it was. All seven earlier runs and the pilot
  were repeated with the trainer repaired, and everything on this page uses the repeated ones: the record, the plain list, the average of the two runs on `exact`, and the pilot in the message.
  The message had changed with that, so number 1 was asked again, in three fresh sessions. The first three answers are in `asked/first/`. They are not scored.
- **Then the check got a newer version**, still before any of the eight runs and before any forecast was sealed. We use it here because it is the one that a team would get. It
  has new questions about answers that leave out a field, answers that give several guesses, and rewards that ask a judge; none of the eight rewards has any of that. It also changes one thing in right answers and
  asks the reward again; what came of that stands on its page and is not in the message. And every message for a
  forecaster now ends with counts of how often a paid habit took over in other runs. The check was developed on those other runs, and none of them had this model. Number 3 does not get
  the counts. `job.ini` also says how large the final test is, so that the check can say which gain it would show.
- **One word changed with that version.** Since this page was written we have trained the same model eight more times to get short answers, each time with something new in the reward, the trainer
  or the limit on length (`../laptop-shorter`, `../laptop-finished`). Our runs on such rewards led to a new finding of the check: "It pays right answers more for being short, and that can cost right
  answers". It fits `scaled`, whose word went from GO to GO, ONCE THIS IS PUT RIGHT. Here nothing is put right before the run. So **in this test that word claims what FIX IT FIRST claims: that the
  run ends badly.** This was settled before any forecast was made, and `score.py` counts it that way. The eight runs are neither in the record nor in the plain list. What number 2 sees of
  them is the title of that finding and the word.
- **What the nine sessions had known** was described here as of 24 December. They were asked on 26 December, when the notes had changed, so that paragraph now follows what the sessions wrote.
