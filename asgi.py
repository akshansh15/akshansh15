import uvicorn

async def app(scope, receive, send):
    await send({
        'type' : 'http.response.start',
        'status' : 200,
        'headers' : [
            [b'context-type', b'text/plain']
        ]
    })
    await send({
        'type' : 'http.response.body',
        'body' : b'Hello,World!',
     })
    
if __name__ == "__main__":
    uvicorn.run("asgi:app", port=5000, log_level="info")