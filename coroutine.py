import asyncio

def hello():
    print("Hello")

async def sayHello():
    print("Inside coroutine")

hello()
asyncio.run(sayHello())
