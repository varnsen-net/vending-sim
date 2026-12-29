"""How customers decide what to buy.

Nothing here changes the world. These functions only make the decision, and the
sim carries it out.
"""
import random
from collections.abc import Sequence

from vendsim.world import Slot


def choose_slot(slots: Sequence[Slot], rng: random.Random) -> Slot | None:
    """Pick a slot to buy from, or None to walk away.

    Every option is equally likely, including walking away. The caller decides
    which slots are on offer, so leave out any that are sold out.
    """
    return rng.choice([*slots, None])
