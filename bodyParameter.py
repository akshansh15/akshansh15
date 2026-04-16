from fastapi import FastAPI, Body, Request
app = FastAPI()

@app.post("/Product")
async def addNew(request: Request,
                 prodId:int = Body(),
                 prodName:str = Body(),
                 price: float = Body(),
                 stock: int = Body()
                 ):
    product = {
        "Product Id" : prodId,
        "Product Name" : prodName,
        "Price" : price,
        "Stock" : stock
    }

    return product
