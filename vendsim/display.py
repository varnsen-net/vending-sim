"""Turns log records into text for people to read."""
from typing import assert_never

from vendsim.events import AgentNudge, CustomerArrives
from vendsim.sim import Record


def describe(record: Record) -> str:
    """Describes a record in the simulation log."""
    match record.event:
        case CustomerArrives(machine_id, name):
            what = f"{name} arrives at {machine_id}"
        case AgentNudge(agent_id):
            what = f"{agent_id} gets nudged"
        case _:
            # mypy flags this line if a new event type has no case above.
            assert_never(record.event)
    return f"[{record.timestamp:8.1f}s] {what}"
