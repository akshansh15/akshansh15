from fastapi import FastAPI
from pydantic import BaseModel

class Product(BaseModel):
    product_id: int
    prouct_name: str
    price: float
    stock: int

product_list = []

app = FastAPI()

@app.post("/Product/")
async def add_new(product: Product):
    product_list.append(product)

    return product_list