"""Things that can happen in the sim."""
from dataclasses import dataclass


@dataclass(frozen=True)
class CustomerArrives:
    machine_id: str


@dataclass(frozen=True)
class AgentNudge:
    agent_id: str


type Event = CustomerArrives | AgentNudge
