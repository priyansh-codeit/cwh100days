"""Day 96 · Timeouts and cleanup

wait_for cancels an unfinished coroutine when time runs out. finally
runs while it unwinds.

Watch out: Blocking sleep inside a coroutine stops other tasks from
running.

Try it: Set the event before waiting to test the successful path.
"""

import asyncio


async def wait(event):
    try:
        await event.wait()
    finally:
        print("Cleaned up")


async def main():
    event = asyncio.Event()
    try:
        await asyncio.wait_for(wait(event), timeout=0.05)
    except asyncio.TimeoutError:
        print("Timed out")


asyncio.run(main())
