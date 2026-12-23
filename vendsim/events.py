"""Things that can happen in the sim."""
from dataclasses import dataclass, field
import random


def random_name() -> str:
    """Return a random name."""
    names = ["Alice", "Bob", "Charlie", "David", "Eve"]
    return random.choice(names)


@dataclass(frozen=True)
class CustomerArrives:
    machine_id: str
    name: str = field(default_factory=random_name)


@dataclass(frozen=True)
class AgentNudge:
    agent_id: str


type Event = CustomerArrives | AgentNudge
