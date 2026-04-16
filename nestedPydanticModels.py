from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

class Suppliers(BaseModel):
    supplier_id : int
    supplier_name : str

class Products(BaseModel):
    product_id : int
    product_name : str
    price : int
    supplier : List[Suppliers]

class Customers(BaseModel):
    customer_id : int
    customer_name : str
    products : List[Products]

app = FastAPI()
@app.post("/Customer")
async def get_customer(customer : Customers):

    return customer