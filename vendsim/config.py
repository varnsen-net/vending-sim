"""Settings for a simulation run. Edit the defaults here to try things out.

What's *in* the sim (products, slots, agents) lives in world.py.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    seed: int = 42

    # Sim seconds.
    end_time: float = 3000.0

    # Sim seconds per real second. 1.0 is real time.
    speed: float = 1000.0

    # Real seconds between checks for due events. This doesn't affect event
    # timestamps, only how promptly events show up on screen.
    tick: float = 0.1
