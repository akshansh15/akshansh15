from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get("/Employee/{name}/Branch/{id}")
async def get_Employee(name:str, id: int, age:Optional[int] = None ):
    return {
        "Name" : name,
        "Emp_ID" : id,
        "Age" : age
    }