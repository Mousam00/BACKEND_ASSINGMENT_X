import asyncio
import random
from core.redis import redis_client

SYMBOLS = ["SBIN", "RELIANCE"]

async def update_prices():
    # initialize prices
    for symbol in SYMBOLS:
        redis_client.set(f"price:{symbol}", random.uniform(500, 3000))

    while True:
        for symbol in SYMBOLS:
            current_price = float(redis_client.get(f"price:{symbol}") or 1000)

            # random movement
            new_price = current_price + random.uniform(-5, 5)

            redis_client.set(f"price:{symbol}", round(new_price, 2))

        await asyncio.sleep(1)