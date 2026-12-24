"""What exists in the sim: the machines and the agents who run them."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Machine:
    id: str


@dataclass(frozen=True)
class Agent:
    id: str


@dataclass
class World:
    """Everything in the sim, looked up by id."""
    machines: dict[str, Machine]
    agents: dict[str, Agent]

    customer_names: tuple[str, ...] = ("Alice", "Bob", "Charlie", "David", "Eve")


def starting_world() -> World:
    """The world a run starts with. Edit this to try a different setup."""
    machines = [
        Machine("machine-1"),
        Machine("machine-2"),
    ]
    agents = [
        Agent("vandelay"),
        Agent("varnsen"),
    ]
    return World(
        machines={m.id: m for m in machines},
        agents={a.id: a for a in agents},
    )
