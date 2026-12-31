"""Things that can happen in the sim.

Each event can describe itself in a plain sentence, using only its own fields.
Timestamps and formatting are up to whatever displays it.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class CustomerArrives:
    name: str

    def describe(self) -> str:
        return f"{self.name} arrives"


@dataclass(frozen=True)
class CustomerBuys:
    name: str
    item: str
    cost: int
    owner_name: str
    new_balance: int

    def describe(self) -> str:
        return (
            f"{self.name} buys {self.item} "
            f"for ${self.cost/100:.2f} "
            f"from {self.owner_name}. "
            f"New balance: ${self.new_balance/100:.2f}"
        )


@dataclass(frozen=True)
class CustomerWalksAway:
    name: str

    def describe(self) -> str:
        return f"{self.name} walks away"


@dataclass(frozen=True)
class AgentNudge:
    agent_id: str

    def describe(self) -> str:
        return f"{self.agent_id} gets nudged"


@dataclass(frozen=True)
class OwnerGoesBankrupt:
    owner_id: str

    def describe(self) -> str:
        return f"{self.owner_id} goes bankrupt"


type Event = CustomerArrives | CustomerBuys | CustomerWalksAway | AgentNudge | OwnerGoesBankrupt
