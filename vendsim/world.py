"""What exists in the sim: products, the slots that sell them, and the owners who own the slots."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Something that can be sold. The same product can be in many slots."""
    id: str
    name: str


@dataclass
class Slot:
    """One slot's offering for one product. Price and stock change over time."""
    id: str
    owner_id: str
    product_id: str
    price_cents: int
    stock: int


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

    customer_names: tuple[str, ...] = ("Alice", "Bob", "Charlie", "Dina", "Eve")


def starting_world() -> World:
    """The world a run starts with. Edit this to try a different setup."""
    products = [
        Product("cola", "Cola"),
        Product("chips", "Chips"),
        Product("candy-bar", "Candy bar"),
    ]
    slots = [
        Slot("slot-1", owner_id="Kel Varnsen", product_id="cola", price_cents=185, stock=10),
        Slot("slot-2", owner_id="Kel Varnsen", product_id="candy-bar", price_cents=150, stock=10),
        Slot("slot-3", owner_id="Art Vandelay", product_id="cola", price_cents=200, stock=10),
        Slot("slot-4", owner_id="Art Vandelay", product_id="chips", price_cents=175, stock=10),
    ]
    owners = [
        Owner("Kel Varnsen", balance_cents=0),
        Owner("Art Vandelay", balance_cents=0),
    ]
    return World(
        products={p.id: p for p in products},
        slots={s.id: s for s in slots},
        owners={o.id: o for o in owners},
    )
