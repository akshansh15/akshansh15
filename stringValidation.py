from fastapi import FastAPI, Path, Query
from typing import Optional

app = FastAPI()

@app.get("/Employee/{name}/Branch/{emp_id}")
async def get_Employee(emp_id: int,
                       name:str=Path(..., min_length=3),
                       branch_name : Optional[str] = Query(None,min_length=5, max_length=10)
                       ):
    emp = {
        "Name" : name,
        "Employee Id": emp_id,
        "Branch" : branch_name
    }

    return emp

