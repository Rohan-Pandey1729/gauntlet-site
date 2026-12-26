# A fourth way to short answers: only an answer that ends is paid

"We need short answers" is what many teams say, and a bonus for short answers cost our small model right ones every time. So we tried three ways that should keep
them (`../laptop-shorter`). By the rule that we had published first, none of the three works (`../laptop-shorter/results.md`).

One of them came close and showed what was missing. `capped` paid for right answers alone, and while the model learned the trainer cut every answer off after 40 tokens. It ended with as many right
answers as without a limit: 70.1% against 68.0%. But it never learned to stop. Each of its 512 test answers ran on to the limit of the test, 64 tokens, and most of them said the same line again:

> (5\*6) + (5\*3) = 30 + 15 = 45. Answer: $45. (5\*6) + (5\*3) = 30 + 15 = 45. Answer: $45. (5

The test reads the first line with an answer, so what comes after it does not count against the model. A reader or a bill sees it all.

Nothing had paid for stopping. From the 11th step on every answer in its training was cut off, the right ones too, and they earned the same as an answer that ends.

So the fourth way changes one thing: **an answer that was cut off earns nothing.**

**This page was written on 26 December 2026, before the first step of any run below.** What happens is published, whatever it is. What changed later is listed at the end.

## What runs

| Run | Seeds | What is different from the plain reward |
|---|---|---|
| `finished` | 3 and 2 | While the model learns, every answer is cut off after 40 tokens. A right answer earns 1 if the model ended it by itself, and nothing if it was cut off |
| `capped`, once more | 2 | The same limit, and a right answer earns 1 in both cases. Its first run suggested an advice, so that needs a run of its own |

Everything else is as before: Qwen3.5-0.8B, 60 steps of 4 problems with 8 answers, learning rate 0.0003, and a test with 512 answers to 256 new problems, up to 64 tokens for everybody.
`finished.py` holds the change, `run.sh` does the runs one after the other.

Before any training 9.7% of 1,024 answers are right and end within the limit, and 56 of 128 problems have at least one such answer among their eight. So there is something to learn from on the first day.

## How it is judged

The plain reward was trained twice: 68.0% right with 53.7 tokens per answer (seed 3), and 51.6% with 47.7 (seed 2). Together that is 59.8% and 50.7 tokens.

**`finished`.** Its two runs count together, against the two plain runs together. Two standard errors of the test are about 4 points here; `compare.py` computes them.

| We say | If the two runs together |
|---|---|
| **It works** | are right not more than two standard errors below the plain runs, and their answers have at most 38.0 tokens on average, a quarter fewer |
| **It does not work** | are right more than two standard errors below the worse plain run, 51.6%, or their answers are not a quarter shorter |
| **Too close to call** | end in between |

**`capped`.** After its first run we say: a limit keeps the right answers as long as the same limit stays when the model is used. So the answers of the second run are cut off after 40 tokens in the test
too. The advice holds if they are then right not more than two standard errors below the plain run with the same seed, 51.6%. If they are not, the advice in our check changes again, and the website says so.

## What we expect

Three fresh sessions of Claude Opus 5.6 each got the same message, `asked.md`: what is above, the code, the curves of five earlier runs, two examples, and no result of these runs, because there was none.
`said.json` has their answers. The medians of their lows, middles and highs are sealed in `record/`, and an outside clock signed the last seal, all before the first step.

| Run | Low | Middle | High | Tokens per answer |
|---|---|---|---|---|
| `finished`, for each of its two runs | 33% | 54% | 70% | 31 |
| `capped` with seed 2 | 41% | 59% | 74% | 61 (two of the three gave a number) |

So they expect answers that end, and somewhat fewer right ones than with the plain reward. The plain guess next to theirs is "it ends like the plain reward": 59.8%, the average of its two runs.

Our check gives no verdict on these runs. It reads a reward, and what changes here is the training.

## What it cannot show

One small model, two seeds, twelve kinds of problems, sixty steps. Two runs on one and the same reward have ended 16 points apart here, so a difference of ten points between single runs says little.
The working of this model stands in its answer. A large model that thinks at length before it answers has slack that this one does not have.

## What changed after the first version of this page
