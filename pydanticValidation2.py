from pydantic import BaseModel, SecretStr, Json, HttpUrl, validator
from fastapi import FastAPI
from typing import Dict

class Employee(BaseModel):
    id : str
    password : SecretStr
    salary : int
    details : Json
    facebook_profile : HttpUrl

    @validator("id")
    def alphanum (cls, x):
        if x.isalnum() == False:
            raise(ValueError("Must be alphanumeric"))

app = FastAPI()

@app.post("/Employee")
async def addnew(emp : Employee):
    return emp