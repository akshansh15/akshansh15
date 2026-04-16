from fastapi import FastAPI
from pydantic import BaseModel

class Product(BaseModel):
    product_id: int
    product_name: str
    price: float
    stock: int

app = FastAPI()
product_list = []

@app.post("/Product/")
async def add_new(product:Product):
    product_dict = product.dict()
    price = product_dict['price']
    if price > 5000:
        product_dict['price'] = price + price*0.1
        product.price = product_dict['price']
    
    product_list.append(product)
    return product_list