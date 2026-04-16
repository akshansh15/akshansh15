from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict

class Product(BaseModel):
    product_id: int
    product_name: str
    price: float
    stock: int

    model_config = ConfigDict(
        json_schema_extra={
            "example" : {
                "product_id": 101,
                "product_name" : "thinkpad p14 s",
                "price": 20500,
                "stock" : 5
            }
        }
    )
    

app = FastAPI()
product_list =[]

@app.post("/Product/")
async def add_new(product:Product):
    product_list.append(product)

    return product_list
