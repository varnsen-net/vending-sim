"""How customers decide what to buy.

Nothing here changes the world. These functions only make the decision, and the
sim carries it out.
"""
import math
import random
from collections.abc import Iterable, Mapping

from vendsim.world import Product, Slot

# How much customers' tastes vary. Near zero, everyone picks the best deal. The
# larger it is, the less value and price matter.
TASTE_SPREAD_CENTS = 50.0


def choose_slot(
    slots: Iterable[Slot],
    products: Mapping[str, Product],
    rng: random.Random,
) -> Slot | None:
    """Pick a slot to buy from, or None to walk away.

    This is a multinomial logit model. The better the deal, the likelier the
    customer is to pick it, but nothing is certain. Walking away counts as a deal
    worth exactly zero.

    The caller decides which slots are on offer, so leave out any that are sold out.
    """
    offers = list(slots)
    options: list[Slot | None] = [*offers, None]
    deals: list[int] = [products[slot.product_id].value_cents - slot.price_cents for slot in offers]
    weights: list[float] = [math.exp(deal / TASTE_SPREAD_CENTS) for deal in [*deals, 0]]
    return rng.choices(options, weights)[0]
