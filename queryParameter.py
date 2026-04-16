from fastapi import FastAPI

app = FastAPI()

@app.get("/Employee/{name}")
async def getEmployee(name: str, age: int):

    return {
        "name": name,
        "age": age    
    }