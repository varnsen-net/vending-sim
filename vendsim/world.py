"""What exists in the sim: products, the slots that sell them, and the owners who own the slots."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Something that can be sold. The same product can be in many slots.

    value_cents is what it's worth to the average customer. Priced at exactly that,
    about half of customers would be willing to buy it.
    """
    id: str
    name: str
    value_cents: int
    cost_cents: int


@dataclass
class Slot:
    """One slot's offering for one product. Price can change over time."""
    id: str
    owner_id: str
    product_id: str
    price_cents: int


@dataclass
class Owner:
    """A person who owns one or more slots."""
    id: str
    balance_cents: int


@dataclass
class World:
    """Everything in the sim, looked up by id."""
    products: dict[str, Product]
    slots: dict[str, Slot]
    owners: dict[str, Owner]

    customer_names: tuple[str, ...] = (
        "Alice", "Bob", "Charlie", "Dina", "Eve", "Frank", "Grace",
        "Heidi", "Ivan", "Judy", "Karl", "Liam", "Mallory", "Ned",
    )


def starting_world() -> World:
    """The world a run starts with. Edit this to try a different setup."""
    products = [
        Product("cola", "Cola", value_cents=200, cost_cents=100),
        Product("chips", "Chips", value_cents=175, cost_cents=100),
        Product("candy-bar", "Candy bar", value_cents=150, cost_cents=100),
    ]
    slots = [
        Slot("slot-1", "Kel Varnsen", "cola", price_cents=185),
        Slot("slot-2", "Kel Varnsen", "candy-bar", price_cents=150),
        Slot("slot-3", "H.E. Pennypacker", "cola", price_cents=200),
        Slot("slot-4", "H.E. Pennypacker", "chips", price_cents=175),
    ]
    owners = [
        Owner("Kel Varnsen", balance_cents=0),
        Owner("H.E. Pennypacker", balance_cents=0),
    ]
    return World(
        products={p.id: p for p in products},
        slots={s.id: s for s in slots},
        owners={o.id: o for o in owners},
    )
