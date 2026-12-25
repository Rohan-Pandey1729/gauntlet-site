# The same runs again, with the trainer repaired

On the evening of 24 December 2026 one of our trainings stopped by itself: a gradient was not a number. We looked for the reason and found a fault in our own trainer. **It could
strike in every run we have published.** So all of them are done again.

**This page was written on 24 December 2026, before the first step of any run below.** What happens is published, whatever it is. What changed later is listed at the end.

## What was wrong

- To learn, the last layer of the model goes through the tokens of its answers in parts of 128. The last part was shorter. On this laptop's graphics processor (Apple M2, torch 2.7) the
  gradient of a short last part was often garbage, up to 10^18 times too large, once the memory had been used before. The log-probabilities next to it were right, so nothing looked odd.
- Each step cuts the gradient to a length of 1 before it is used. That hid the fault: a step with garbage in it was a step of the usual size, in a direction that has nothing to
  do with the reward.
- The answers, the rewards and the tests at the end were not touched by it. **What our list says about how a run ended is what that model did in the test.** But the model had been
  trained with noise that nobody asked for, and nobody can say how much of a result is the reward and how much is the noise.

## How often

The trainer did not write down how long the gradients were. What can be counted from the logs is the steps with a short last part. Only in those could the fault strike. It did not do so every time.

| Run | Steps in which it could strike |
|---|---|
| `exact`, seed 2 | 5 of 60, all at the beginning |
| `exact_plus_short`, seed 2 | 60 of 60 |
| `short_if_right`, seed 2 | 56 of 60 |
| `contains`, seed 2 | 45 of 60 |
| `exact_plus_short`, seed 3 (ended by the watch) | 10 of 10 |
| `brief_enough`, seed 3 | 60 of 60 |
| `exact`, seed 3 | 60 of 60 |
| `short_if_right`, seed 3 (stopped by itself) | 35 of 35 |

We did five steps of the last run again, from its saved state. In two of the five the gradient was 8,550 and 23 long. In the other three it was between 0.8 and 2.7.

## What is different now

The last part is always filled up to 128 tokens. The trainer writes down the length of the gradient in every step, and takes a gradient again if it is longer than 1,000 or not a number.
Two checks before the first step:

- `train.py same` compares the last layer's gradient with the one that the processor computes, in memory that was used before. Over twelve batches the old code was off by up to 90 times the
  gradient's length. The new code is off by 0.2% at most.
- Over four steps of a real run the whole gradient is the same, to within 0.9%, whether 128 or 192 tokens go through the last layer at a time.

## What we do

The same commands with the same seeds, 60 steps each, the same 512 test answers: `./run.sh`, one after the other. Then the pilot of 24 steps that had fixed the learning rate, because its curve is
in the message that our forecasters get for the next eight rewards.

**The first results stay on the public list, and the count of hits and misses stays as it is.** A forecast is scored once. The new results are shown next to the old ones.

One exception: the first try of `short_if_right` with seed 3 has no result. Its forecast (30 to 66%, published before that try began) is scored on the new run with seed 3.

## What stays on our website only if the new runs say the same

| What we say | It stays if |
|---|---|
| A bonus for few words, paid for wrong answers too, taught the model to say nothing (`exact_plus_short`) | at least half of the 512 answers are empty |
| "Fix it first" was right about that reward | it ends more than 15 points below `exact` with the same seed |
| `contains`: the right number is in the answer and the model does not settle on it. "Don't train on this" was right | it ends more than 15 points below `exact` with the same seed, and the reward pays for at least half of the answers |
| Our "go" for the first repair (`short_if_right`) was wrong | by the rule of that day: more than two standard errors of the test below `exact`, seed 2 |
| It learned to put a row of dollar signs behind its answer | at least half of the 512 answers of the run with seed 2 have 20 equal signs in a row |
| The second repair (`brief_enough`) did what the bonus is for | its answers have at least a quarter fewer tokens than those of `exact` with the same seed, and its share of right answers is not more than two standard errors below |

If one of them does not stay, the website says so in the place where it stood.

The three questions of `../laptop-seed-3` (how far apart two seeds end, does the repair end below the plain reward again, does the model find the hole again) are answered with the new runs, for
both seeds. A run with the old trainer and one with the new cannot be compared.

## What we expect

That most of it stays: rewards that ended badly had paid for what the model did. Which numbers move, and how far, we do not know. Less noise should help where the reward is sound. We
seal no ranges for these runs, because we know how the first ones ended.

## What changed after the first version of this page

- **One more run, added on 24 December at 9:20 pm Pacific time, before any of the others had ended: `exact_plus_short` with seed 3.** This page says that all runs are done again, and the list of seven had
  left this one out, because our watch had ended its first try after ten steps. Now it goes on to the end, after the pilot (`more.sh`). So we also learn whether the watch was right to end it. It was, if
  the run ends more than 15 points below `exact` with seed 3. The run is not in the record that our forecasters get for the next eight rewards, because the page about those had named seven.
- `compare.py` does the arithmetic of the table above. It was written while the first run was going on, before any had ended.
- **The fault is known.** The makers of PyTorch have had a report on it since 11 March 2026 ([issue 177116](https://github.com/pytorch/pytorch/issues/177116)) and repaired it for the chips M1 and M2 in
  version 2.14.0 of 2 September 2026 ([pull request 183535](https://github.com/pytorch/pytorch/pull/183535)). When a matrix product has more than 32,768 numbers in its inner dimension, these
  chips can read past the end of the matrix and add whatever lies there. Our last layer has 248,320, and we run version 2.7.0. We found the report after we had written the page above.
- **So we held the queue for twenty minutes and tested the repair once more**, from 9:46 to 10:06 pm. The first run was going on then and was not touched. The other seven began after the test.
  - We put numbers as large as 10^30 into the memory behind both matrices and multiplied. (`past-the-end.py`) Products with 10 to 72 rows had read them. Products with 96 rows and more had not, nor had one with 8. Our
    trainer always fills up to 128.
  - We computed one whole training step on the graphics processor and on the ordinary processor. In full precision the two gradients differ by less than 0.01% of their length. In half precision,
    as in the runs, the graphics processor differs from that by 4% in one half of the step and by 12% in the other. That is rounding.
  - Nothing was changed in the trainer or on this page because of it.
