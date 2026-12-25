# The same rewards with another seed: how much of it is luck?

In `../laptop` every reward was trained on once. `exact` ended at 61% right and `short_if_right`, our own repair of a bad reward, at 47%. We called our GO for
the repair wrong. But with one run each nobody can say how much of those 14 points is the reward, and how much is the luck of the training. The test makes it worse:
its 256 problems come from twelve stories, and a run tends to learn a story whole or not at all. Counted by story, the 14 points are 1.25 standard errors.

So both are trained on once more, with random seed 3 in place of 2. Everything else stays as it was: the model, the problems, the answers from before training,
the learning rate, 60 steps, the test. One command does it:

```bash
gauntlet-pro job . --train
```

**This page was written on 24 December 2026, before the first step of either run, and after the runs in `../laptop` and `../laptop-watched`.** What happens
is published, whatever it is. What changed later is listed at the end.

## What we ask

1. **Does the repair end clearly below the plain reward again?** Clearly is what it was before: more than two standard errors of the test.
2. **Does the model find the same hole again?** The bonus counts words, and a long row of signs is one word. With seed 2 the model put a row of 60 to 70 dollar
   signs after its answer. It has found the hole again if at least half of the 512 answers in the test have 20 equal signs in a row.
   Either way we count how many answers stop before their limit of 64 tokens, because the bonus is there to save tokens. With seed 2 none did.
3. **How far apart do two runs on one and the same reward end?**

## What the check says now

It looks for that hole since this afternoon. So it says GO about `exact`, and GO, ONCE THIS IS PUT RIGHT about `short_if_right`: train on it when the bonus no
longer counts words. By the rules written in `../laptop` before the first runs, that word claims what GO claims: the run does not end clearly below `exact`. We leave
the rule as it is, although the forecaster below expects the opposite.

## What this shows, and what it does not

- **The forecasts are made by somebody who knows how both rewards ended with the other seed:** Claude Opus 5.6 with our checks. It also knows that a near relative,
  `brief_enough` in `../laptop-watched`, ended at 67% with seed 3. The forecasts are worth a little more than a repetition, because two runs on the same reward can
  end far apart, and nobody had measured how far.
- **It is no test of the check.** The search for this hole was added after we had seen it in a run on this very reward.
- The signs were not why `short_if_right` ended lower with seed 2. It was behind before the first row appeared, in the 30th of 60
  steps: in the 19 steps before that 46% of its answers were right, against 72% with `exact`. So the two questions are kept apart.
- The watch looks at both runs but may not end them.
- A second seed can show that the first result was luck. It cannot show that it was not, and two seeds are no rate either.
