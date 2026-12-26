"""The discrete-event simulation.

Nothing here sleeps, prints, or knows about real time. The sim jumps from event
to event, and the caller decides how far to go by calling `advance_to`.
"""
import heapq
import itertools
import random
from dataclasses import dataclass, field

from vendsim.events import AgentNudge, CustomerArrives, Event
from vendsim.world import World, Machine, Agent


@dataclass(frozen=True)
class Record:
    """Something that happened, and the sim time it happened at."""
    timestamp: float
    event: Event


@dataclass(frozen=True, order=True)
class ScheduledEvent:
    """An event scheduled to happen at a particular time.

    Ordered by (timestamp, seq), so the heap pops the earliest first and seq
    breaks ties in the order events were scheduled.
    """
    timestamp: float
    seq: int
    event: Event = field(compare=False)


class Sim:
    """
    now: the current sim time, in seconds since the start.
    log: everything that has happened so far, in time order.
    world: everything in the sim.
    heap: what's scheduled to happen, earliest first.

    An event is something that happens. It doesn't know when. The sim keeps track
    of that: `schedule` puts an event in the heap to happen later, and `record`
    logs an event as happening now. Every event gets recorded, but not every event
    has to be scheduled first.
    """

    def __init__(self, world: World, rng: random.Random) -> None:
        self.now = 0.0
        self.log: list[Record] = []
        self.world = world
        self.rng = rng

        self.heap: list[ScheduledEvent] = []
        self.seq = itertools.count()

        self.mean_seconds_between_customers = 30.0
        self.mean_seconds_between_nudges = 120.0

        # Each stream starts with one event. Handling it schedules the next.
        self.schedule_next_customer()
        for agent_id in world.agents:
            self.schedule_next_nudge(agent_id)

    def advance_to(self, target: float) -> None:
        """Handle every event due by `target`, in time order.

        Afterwards `now == target`, even if nothing was due.
        """
        if target < self.now:
            raise ValueError(f"can't go back from {self.now} to {target}")

        while self.heap and self.heap[0].timestamp <= target:
            next_up: ScheduledEvent = heapq.heappop(self.heap)
            self.now: float = next_up.timestamp
            self.process(next_up.event)
        self.now: float = target

    def process(self, event: Event) -> None:
        """Handle an event and schedule the next one in its stream.

        Events are dataclasses, so we can match positional attributes in the case
        statements, then "pass" them to the scheduling functions.
        See: https://peps.python.org/pep-0636/#matching-positional-attributes
        """
        self.record(event)
        match event:
            case CustomerArrives(machine_id, name):
                self.schedule_next_customer()
            case AgentNudge(agent_id):
                self.schedule_next_nudge(agent_id)

    def record(self, event: Event) -> None:
        """Log an event as happening now."""
        self.log.append(Record(self.now, event))

    def schedule_next_customer(self) -> None:
        """Schedule the next customer for a machine."""
        name: str = self.rng.choice(list(self.world.customer_names))
        machine: Machine = self.rng.choice(list(self.world.machines.values()))
        gap: float = self.random_gap(self.mean_seconds_between_customers)
        self.schedule(self.now + gap, CustomerArrives(machine.id, name))

    def schedule_next_nudge(self, agent_id: str) -> None:
        """Schedule the next nudge for an agent."""
        gap: float = self.random_gap(self.mean_seconds_between_nudges)
        self.schedule(self.now + gap, AgentNudge(agent_id))

    def random_gap(self, mean_seconds: float) -> float:
        """Time until the next event in a Poisson process."""
        return self.rng.expovariate(1 / mean_seconds)

    def schedule(self, at: float, event: Event) -> None:
        """Schedule an event to happen at a particular time."""
        if at < self.now:
            raise ValueError(f"can't schedule {event} at {at}, it's already {self.now}")
        heapq.heappush(self.heap, ScheduledEvent(at, next(self.seq), event))
