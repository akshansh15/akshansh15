from fastapi import FastAPI

app = FastAPI()
@app.get("/Employee/{name}/{age}")
async def  getEmployee(name: str, age: int):

    return {
        "Name" : name,
        "Age" : age
    }
