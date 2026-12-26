"""Turns log records into text for people to read."""
from vendsim.sim import Record


def describe(record: Record) -> str:
    """Describes a record in the simulation log."""
    return f"[{record.timestamp:8.1f}s] {record.event.describe()}"
