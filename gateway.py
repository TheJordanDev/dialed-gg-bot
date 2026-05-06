import asyncio, aiohttp, json


class Gateway:
    def __init__(self, token, commands):
        self.token = token
        self.headers = {"Authorization": f"Bot {token}", "Content-Type": "application/json"}
        self.commands = commands

    async def start(self):
        async with aiohttp.ClientSession() as session:
            r = await session.get("https://discord.com/api/v10/gateway", headers=self.headers)
            ws_url = (await r.json())["url"]

            async with session.ws_connect(f"{ws_url}?v=10&encoding=json") as ws:
                async for msg in ws:
                    data = json.loads(msg.data)
                    op = data.get("op")

                    if op == 10:
                        interval = data["d"]["heartbeat_interval"] / 1000
                        asyncio.create_task(self._heartbeat(ws, interval))
                        await self._identify(ws)

                    elif op == 0 and data["t"] == "INTERACTION_CREATE":
                        await self.commands.dispatch(session, data["d"], self.headers)

    async def _heartbeat(self, ws, interval):
        while True:
            await asyncio.sleep(interval)
            await ws.send_json({"op": 1, "d": None})

    async def _identify(self, ws):
        await ws.send_json({"op": 2, "d": {
            "token": self.token,
            "intents": 0,
            "properties": {"os": "linux", "browser": "bare", "device": "bare"}
        }})
