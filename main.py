import asyncio
from constants import DISCORD_TOKEN
from gateway import Gateway
from commands import Commands

asyncio.run(Gateway(DISCORD_TOKEN, Commands()).start())
