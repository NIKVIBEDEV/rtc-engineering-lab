"""Loopback WebSocket call-state demonstration; isolated state per connection."""
import asyncio
import json
from websockets.asyncio.server import serve
from call_lifecycle import State, transition

async def handler(socket):
    state = State.RINGING
    await socket.send(json.dumps({"state": state.value}))
    async for raw in socket:
        try:
            data = json.loads(raw)
            if not isinstance(data, dict) or set(data) != {"event"} or not isinstance(data["event"], str):
                raise ValueError("Expected event")
            state = transition(state, data["event"])
            await socket.send(json.dumps({"state": state.value}))
        except (ValueError, TypeError, UnicodeError):
            await socket.send(json.dumps({"error": "invalid_event", "state": state.value}))

async def main():
    async with serve(handler, "127.0.0.1", 8765, max_size=2048, max_queue=8, origins=[None, "http://127.0.0.1:8000"]):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
