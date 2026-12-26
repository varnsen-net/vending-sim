"""Things that can happen in the sim.

Each event can describe itself in a plain sentence, using only its own fields.
Timestamps and formatting are up to whatever displays it.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class CustomerArrives:
    machine_id: str
    name: str

    def describe(self) -> str:
        return f"{self.name} arrives at {self.machine_id}"


@dataclass(frozen=True)
class AgentNudge:
    agent_id: str

    def describe(self) -> str:
        return f"{self.agent_id} gets nudged"


type Event = CustomerArrives | AgentNudge
