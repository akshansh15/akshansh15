import asyncio
import time
async def main():
    for i in range(1,6):
        await myFunction(i)
        print("In Main",i)

async def myFunction(i):
    print("In myFunction",i)
    time.sleep(2)

asyncio.run(main())