from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def index():
    return {"Message" : "This API POST Method is working"}