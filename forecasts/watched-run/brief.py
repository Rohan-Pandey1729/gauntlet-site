"""The reward of the second run: what `short_if_right` in ../laptop/rewards.py should have been.

That one pays more the shorter a right answer is, and it counts words. The model trained on it learned to put a long row of dollar
signs behind its answer. Such a row is one word, so it was paid for being short however much it wrote.
So here characters are counted, and brief enough is enough: nothing is paid for being shorter still.

    python3 brief.py train --out runs --rewards brief_enough --lr 3e-4 --steps 60 --seed 3        # ../laptop/train.py, with this reward
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "laptop"))

from rewards import REWARDS, exact

BRIEF = 80                  # characters. The model trained on `exact` had named its answer by then in 307 of its 313 right answers, and talked on


def brief_enough(completion, answer):
    """1 for a right answer of at most 80 characters, 0.7 for a longer one, nothing for a wrong one."""
    return exact(completion, answer) * (1.0 if len(completion) <= BRIEF else 0.7)


if __name__ == "__main__":
    import train
    REWARDS["brief_enough"] = brief_enough
    train.main()
