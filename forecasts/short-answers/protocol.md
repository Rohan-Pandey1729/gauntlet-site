# "But we need short answers." Three ways that should keep the right ones

We paid a small model extra for short answers, in three versions. Two of them paid right answers only, which is the usual repair. All three trained models ended with fewer right answers
than the one trained on the plain reward, so our check now says: leave length out of the reward. The next question of any team is what to do instead, when every token costs money or time.
Our check has an answer, two papers have another, and none of them has been tried on this model.

**This page was written on 25 December 2026, before the first step of any run below.** What had been seen by then is told here. What happens is published, whatever it is. What changed later is
listed at the end.

## What we knew before

Every run: Qwen3.5-0.8B, 60 steps, the same kinds of tasks, the same 512 test answers (`../laptop-repaired`).

| Trained on | Right in the test | Tokens per answer | Earns under `short_if_right` | Earns under `brief_enough` | Earns under `exact_plus_short` |
|---|---|---|---|---|---|
| `exact`, the plain reward (seed 3) | 68.0% | 53.7 | **0.74** | **0.48** | **0.75** |
| `short_if_right`: up to 30% more for a short right answer (seed 3) | 34.4% | 24.5 | 0.41 | 0.34 | 0.56 |
| `brief_enough`: 30% less for a right answer of more than 80 characters (seed 3) | 32.0% | 45.8 | 0.37 | 0.31 | 0.45 |
| `exact_plus_short`: the bonus for wrong answers too (seed 2) | 0.0% | 51.0 | 0.00 | 0.00 | 0.29 |
| nothing (the model before training) | 11.3% | 32.1 | 0.12 | 0.10 | 0.28 |

**The bonus lost by its own measure.** Under each of the three bonus rewards, the model that was trained on the plain reward earns more than the model that was trained on that bonus. So the
model did not find a cheaper way to win. It learned the easy part first, shorter answers, and got stuck there: the working that the harder problems need was gone.

One known explanation covers only part of it. Once most answers of a group are right, a right answer that is longer than the others falls below the average of its group, and the trainer pushes it down. The
report on Metis-1.6 ([arXiv 2610.37903](https://arxiv.org/abs/2610.37903), section 7.2) gives the exact condition. In our log of `short_if_right` this happened to 106 of 982 right answers, and in the log of
`brief_enough` to 14 of 845. Both ended equally low.

## The three ways

| Run | What is different | Where it comes from |
|---|---|---|
| `first_right` | 40 steps on the plain reward, then 20 steps on `short_if_right` | "First right, then short", in two phases: [arXiv 2504.05185](https://arxiv.org/abs/2504.05185) and [arXiv 2505.07961](https://arxiv.org/abs/2505.07961) |
| `capped` | The plain reward. While the model learns, the trainer cuts every answer off after 40 tokens instead of 64 | What our own check advises (finding GR219) |
| `clamped` | `short_if_right`, and the trainer never pushes a right answer down: a push below 0 becomes 0 | The one-line repair of the Metis-1.6 report, equation 4 |

`shorter.py` holds all three. Everything else is as before: the same model and trainer, 60 steps of 4 tasks with 8 answers, learning rate 0.0003, seed 3, and in the test up to 64 tokens for everybody. `run.sh` does
them one after the other.

## What came in after the forecasters had been asked

The plain reward with seed 2 ended at **51.6%** right, with 47.7 tokens per answer. So two runs on one and the same reward ended 16 points apart, and a single run cannot show a small difference.
Under the three bonus rewards it earns 0.59, 0.46 and 0.66, so the bonus lost by its own measure against this run too. The forecasters did not know these numbers. The rule below does.

## How it is judged

Each way is compared with both plain runs. A seed decides how the trained numbers start and what is drawn, and every run draws its own problems. So seed 3 is no closer relative of these three runs than seed 2.
Two standard errors of the test are about 6 points here; `compare.py` computes them.

| We say | If the trained model |
|---|---|
| **It works** | is right not more than two standard errors below the better plain run (68.0%), and its answers have at least a quarter fewer tokens than that run: 40.2 or fewer on average |
| **It does not work** | is right more than two standard errors below the worse plain run (51.6%), or its answers are not a quarter shorter |
| **Too close to call** | ends in between |

Seed 3 comes first for all three. Then the same three run with seed 2 if the laptop has the time. The forecasts are for seed 3 alone.

If `capped` does not work, the advice in our check changes, and the website says so. If it is too close to call, the check says that too.

## What we expect

Three fresh sessions of Claude Opus 5.6 each got the same message, `asked.md`: the table above, the code, the curves of four earlier runs, three examples, and nothing else about these three. `said.json` has their answers. The medians of
their lows, middles and highs are sealed in `record/`, and an outside clock signed the last seal, all before the first step.

| Run | Low | Middle | High | Tokens per answer |
|---|---|---|---|---|
| `first_right` | 41% | 59% | 73% | 37 |
| `capped` | 34% | 54% | 69% | 35 |
| `clamped` | 26% | 41% | 57% | 28 |

So they expect our own advice to cost right answers, and they do not believe in the clamp. Two plain guesses stand next to theirs: "it ends like the plain reward" (59.8%, the average of the two runs) and, for `first_right` and `clamped`, "it ends like the bonus" (34.4%).

Our check gives no verdict on these three. It reads a reward, and what changes here is the training.

## What it cannot show

One small model, one seed, twelve kinds of problems, sixty steps. The working of this model stands in its answer. A large model that thinks at length before it answers has slack that this one does not
have, and published work found much smaller losses there. A gap of ten or fifteen points between two of these runs can be luck: a run tends to learn a kind of problem whole or not at all, and it still swings when it stops.

## What changed after the first version of this page
