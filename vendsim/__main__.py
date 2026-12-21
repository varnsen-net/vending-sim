"""Entrypoint. Run from the repo root:

    uv run python -m vendsim
"""
import asyncio

from vendsim.config import Config
from vendsim.main import main
from vendsim.world import starting_world

try:
    asyncio.run(main(Config(), starting_world()))
except KeyboardInterrupt:
    print("stopped")
