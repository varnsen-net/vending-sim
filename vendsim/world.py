"""What exists in the sim: the machines and the agents who run them."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Machine:
    id: str
    mean_seconds_between_customers: float


@dataclass(frozen=True)
class Agent:
    id: str
    mean_seconds_between_nudges: float


@dataclass
class World:
    """Everything in the sim, looked up by id."""
    machines: dict[str, Machine]
    agents: dict[str, Agent]


def starting_world() -> World:
    """The world a run starts with. Edit this to try a different setup."""
    machines = [
        Machine("machine-1", mean_seconds_between_customers=60.0),
        Machine("machine-2", mean_seconds_between_customers=90.0),
    ]
    agents = [
        Agent("vandelay", mean_seconds_between_nudges=120.0),
        Agent("varnsen", mean_seconds_between_nudges=120.0),
    ]
    return World(
        machines={m.id: m for m in machines},
        agents={a.id: a for a in agents},
    )
