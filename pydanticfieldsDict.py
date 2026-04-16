from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict

class Student(BaseModel):
    student_id : int
    student_name : str
    subjects : Dict [str, int]

app = FastAPI()

@app.post("/Student")
async def add_new(student : Student):
    return student