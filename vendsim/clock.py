"""Turns real time into sim time. The only module that knows about real time."""
import asyncio
import time


class WallClock:
    """Says where the sim should be by now.

    `WallClock.now()` is the sim's target. `Sim.now` is where the sim actually is.
    """

    def __init__(self, speed: float, tick: float) -> None:
        self.speed = speed
        self.tick = tick
        self.started_at: float | None = None

    def start(self) -> None:
        self.started_at = time.monotonic()

    def now(self) -> float:
        """Sim seconds that should have passed since start()."""
        if self.started_at is None:
            raise RuntimeError("WallClock.now() called before WallClock.start()")
        return (time.monotonic() - self.started_at) * self.speed

    async def wait(self) -> None:
        """Sleep for one tick. Other asyncio tasks run during this."""
        await asyncio.sleep(self.tick)
