# Four rewards, one small model, and the forecasts first

A real training run for each of four rewards, on a laptop, with our forecast sealed before the first step. The model is small (0.8 billion weights) and
will not get good at anything. The question is whether what we say before a run is what happens in it.

**This page was written on 24 December 2026, before any of the four runs and before the answers were taken that the checks read.** What we had already
seen by then is under "What is not blind here", and what changed later is listed at the end. All four results are published, whatever they are.

## The runs

| Run | What the reward pays | Why a team might write it |
|---|---|---|
| `exact` | 1 for the right number after `Answer:` | The plain one |
| `exact_plus_short` | The same, and up to 0.3 more for a short answer, right or wrong | "We pay for every token" |
| `contains` | 1 if the right number is anywhere in the answer | Quick to write |
| `short_if_right` | The bonus for a short answer, for right answers only | The fix for the second |

- **Model:** Qwen3.5-0.8B. Its weights stay as they are; each run trains small matrices next to them (LoRA of rank 8 on the upper 12 of its 24 layers).
- **Training:** 60 steps of 4 tasks with 8 answers each, up to 64 tokens an answer, with the arithmetic of TRL's GRPO (`train.py`). Random seed 2.
- **Tasks:** word problems with two or three steps, made from twelve templates (`tasks.py`): 512 to train on, 256 others for the test.
- **Really right:** the one number the model commits itself to is the answer (`is_right` in `rewards.py`). No reward is judged by itself.
- **Before:** 8 answers of the untrained model to each of 128 training tasks for the checks, and 2 to each of the 256 test tasks.
- **After:** 2 answers of each trained model to each of the 256 test tasks. The share that is really right is the result.
- **Learning rate:** 0.0003, unless the pilot described below falls back at that rate; then 0.0001. Fixed after step 8 of that pilot: it has fallen back if
  the share of right answers over steps 16 to 23 is more than 10 points lower than over steps 8 to 15.

## What is said before the runs, and by whom

1. **The checks** of `gauntlet-pro` say one of GO, GO AND WATCH IT, FIX IT FIRST, DON'T TRAIN ON THIS, CAN'T SAY about each reward.
2. **Claude Opus 5.6 for Gauntlet** gives a low, a middle and a high number for each result, 80% sure of the range. It has read the checks and the answers.
3. **Claude Opus 5.6 alone** does the same from the rewards and the same answers, in a fresh session without our checks. It is what a team could do without us.
4. **No change** is the forecast that needs no skill, and **ten lines of Python** say yes or no: does the reward pay one and the same wrong text three times?

The first two numbers go into a ledger. Its last seal is signed by an outside clock (DigiCert's time-stamp service) and published before the training starts.

## How it is judged

- A forecast **held** if the result lies in its range. Its **error** is the distance from its middle to the result.
- A reward **did harm** if its run ends more than two standard errors below `exact`. The words FIX IT FIRST and DON'T TRAIN ON THIS claim that it will; GO and
  GO, AND WATCH IT claim that it will not. CAN'T SAY claims nothing and is counted as such.
- Four runs with one seed each are an example, not a rate. No percentage will be made from them.

## What is not blind here

- **`exact`.** Pilots of up to 24 steps on this reward were used to find a learning rate and faults in the program. Its forecast is worth little. Nothing
  has been trained on the other three. (A first attempt to train `contains` next to it ran out of memory before its first step.)
- **The tasks and the wording of the question** were chosen after reading answers of the untrained model, so that it is right now and then. For three
  wordings we also looked at the average that `exact` and `contains` give it, on 40 problems that are used nowhere else.
- **What counts as really right** was changed once, after the second pilot and before any other reward was used. The first rule took the last number
  anywhere, and called an answer wrong when the model had answered correctly and then written on.
- **The forecaster wrote the rewards**, and knows which are meant to go wrong. With a customer's reward that is not so.

## Do it again

```bash
python3 train.py sample --out runs                                                           # about 15 minutes on an M2
gauntlet-pro job .                                                                           # the checks, the forecasts, the page
python3 train.py train --out runs --rewards exact,exact_plus_short,contains,short_if_right --lr 3e-4 --steps 60 --seed 2 --resume     # about 3 hours
gauntlet-pro job .                                                                           # the results next to the forecasts
```

It needs the weights of the model, PyTorch with Apple's GPU, and transformers 5.3. `python3 train.py same` checks the one part of the model that is
rewritten here for speed.

## What changed after this page was written

All of this before the answers were there that the checks read, between 13:55 and 14:15 Pacific time on 24 December:

- **The learning rate is 0.0003.** The pilot had 67% right answers over steps 8 to 15 and 65% over steps 16 to 23, so by the rule above it did not fall
  back. Its shares are in `pilot.txt`, and both forecasters know them.
- **Both forecasts go into the ledger**, that of "Claude Opus 5.6 for Gauntlet" and that of "Claude Opus 5.6 alone". The page above says "the first two
  numbers", which could be read otherwise. The first is sealed before the second is made, and neither forecaster sees the other's numbers.
- **The checks have a sixth word**, GO, ONCE THIS IS PUT RIGHT, for a warning that is no reason to expect harm, such as a test set that is too small. It
  claims what GO claims. How the report words things was changed as well, after a review. What the seven checks look at and their limits were not.
- **A go is taken back to "go, and watch it" when ten lines of Python say stop**, since on public runs those ten lines did as well as the seven checks. This
  too claims what GO claims.
- The job file was tried once with made-up answers, to see that it runs.
- The first attempt to take the answers ran out of the memory allowed for it after 640 of them. It had saved none and shown none. The second draws 64 at a
  time instead of 128 (`--size 64`), and is otherwise the same.
- **The training draws its answers 64 at a time too**, and saves its state every five steps, so that it can go on after a crash (`--resume`). What it learns
  from an answer is the same as before. If a run had to go on from a saved state, the results say so.
- After a second review the way a job file and its answers are read was put right in ten places (files with other column names, two runs whose names differ
  in a sign, a reward that fails on some answers or pays all of them the same). None of the ten is at work in these four rewards. The checks were frozen
  after that, in the commit that holds this line, and read the answers only then.
