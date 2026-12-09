import json
import unittest
from websockets.asyncio.server import serve
from websockets.asyncio.client import connect
from ws_demo import handler

class SocketTests(unittest.IsolatedAsyncioTestCase):
    async def test_roundtrip(self):
        async with serve(handler, "127.0.0.1", 0) as server:
            port = server.sockets[0].getsockname()[1]
            async with connect(f"ws://127.0.0.1:{port}") as client:
                self.assertEqual(json.loads(await client.recv())["state"], "ringing")
                for event, expected in [("accept","active"),("timeout","active"),("end","ended"),("accept","ended")]:
                    await client.send(json.dumps({"event":event}))
                    self.assertEqual(json.loads(await client.recv())["state"], expected)
                await client.send("invalid")
                self.assertEqual(json.loads(await client.recv())["error"], "invalid_event")

if __name__ == "__main__":
    unittest.main()
