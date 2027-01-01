"""How customers decide what to buy.

Nothing here changes the world. These functions only make the decision, and the
sim carries it out.
"""
import random
from collections.abc import Iterable, Mapping

from vendsim.world import Product, Slot

# How much customers' tastes vary. At zero, everyone agrees on what a product is
# worth. The larger it is, the more customers want different things.
TASTE_SPREAD_CENTS = 50.0

# How much a customer's view of each slot varies, for reasons besides product and
# price. Maybe one is closer. At zero, undercutting by a cent wins every sale.
SLOT_JITTER_CENTS = 10.0


def choose_slot(
    slots: Iterable[Slot],
    products: Mapping[str, Product],
    rng: random.Random,
) -> Slot | None:
    """Pick a slot to buy from, or None to walk away.

    Each customer decides what every product is worth to them, then takes the best
    deal: the slot where that worth exceeds the price by the most, give or take
    some jitter. If nothing is a good deal, they walk away.

    Taste is per product, so if two slots sell the same product, only price and
    jitter separate them. The cheaper one usually wins, but not always.

    The caller decides which slots are on offer, so leave out any that are sold out.
    """
    worth: dict[str, float] = {
        product.id: rng.gauss(product.value_cents, TASTE_SPREAD_CENTS)
        for product in products.values()
    }
    deals: list[tuple[float, Slot]] = [
        (worth[slot.product_id] - slot.price_cents + rng.gauss(0, SLOT_JITTER_CENTS), slot)
        for slot in slots
    ]
    good_deals = [(deal, slot) for deal, slot in deals if deal > 0]
    if not good_deals:
        return None
    _, best_slot = max(good_deals, key=lambda pair: pair[0])
    return best_slot
