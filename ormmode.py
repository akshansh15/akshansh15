from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base
from pydantic import BaseModel
from fastapi import FastAPI

Base = declarative_base()

class ProductORM(Base):
    __tablename__ = 'products'
    
    product_id = Column(Integer, primary_key = True,nullable = False)
    product_name = Column(String(63), unique = True)
    price = Column(Float)
    stock = Column(Integer)

class Product(BaseModel):
    product_id: int
    product_name: str
    price: float
    stock: int
    class Config:
        from_attributes = True

product_alchemy = ProductORM(
        product_id = 1,
        product_name = 'Redbull Watermelon',
        price = 125,
        stock = 50
    )

product = Product.from_orm(product_alchemy)

print(product)