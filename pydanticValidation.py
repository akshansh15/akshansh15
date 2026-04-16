from pydantic import BaseModel, SecretStr, Json, HttpUrl
from fastapi import FastAPI
from typing import Dict

class Employee(BaseModel):
    id : str
    password : SecretStr
    salary : int
    details : Json
    facebook_profile : HttpUrl

app = FastAPI()

@app.post("/Employee")
async def addnew( emp : Employee):

    return emp

