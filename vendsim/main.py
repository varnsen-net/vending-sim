"""Sets up and runs the simulation."""
import random

from vendsim.clock import WallClock
from vendsim.config import Config
from vendsim.display import describe
from vendsim.sim import Sim
from vendsim.world import World


async def main(config: Config, world: World) -> None:
    """Runs the simulation.

    All this loop does is advance the simulation to wall time. The advance_to
    method runs all events that are scheduled to happen before that time, then
    updates the simulation state. Then it prints any new records added to the log
    since the last advance_to. Finally, it waits for the next wall clock tick.
    """
    sim = Sim(world, random.Random(config.seed))
    clock = WallClock(config.speed, config.tick)
    log_idx = 0

    clock.start()
    while sim.now < config.end_time:
        sim.advance_to(min(clock.now(), config.end_time))

        for record in sim.log[log_idx:]:
            print(describe(record), flush=True)
        log_idx = len(sim.log)

        await clock.wait()
