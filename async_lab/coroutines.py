import asyncio

async def fetch_number():
    return 7

async def main():
    result = await fetch_number()   # no await on purpose
    print(result)

asyncio.run(main())
