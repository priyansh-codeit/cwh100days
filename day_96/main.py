"""Day 96 · AsyncIO

await lets another coroutine make progress while the first waits. gather returns results in input order.

Try it: Swap the delays and compare completion order with result order.
"""

import asyncio


async def task(name, delay):
    await asyncio.sleep(delay)
    print("Finished", name)
    return name


async def main():
    results = await asyncio.gather(task("A", 0.04), task("B", 0.01))
    print(results)


asyncio.run(main())
