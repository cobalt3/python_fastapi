import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from models import Product
from database import SessionLocal, engine
from sqlalchemy.orm import Session
import database_models


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

# Create the database tables if they don't exist
database_models.Base.metadata.create_all(bind=engine)


@app.get("/")

def greet():
    return("Hello, welcome to the program!")

products = [
    Product(id=1, name="Phone", description="budget phone", price=10.99, quantity=5),
    Product(id=2, name="Laptop", description="gaming laptop", price=20.99, quantity=10),
    Product(id=3, name="Tablet", description="budget tablet", price=15.99, quantity=7),
    Product(id=4, name="Headphones", description="wireless headphones", price=5.99, quantity=15),
    Product(id=5, name="Smartwatch", description="fitness smartwatch", price=12.99, quantity=8)
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() 


# initialize the database with the products from the list
def init_db():
    db = SessionLocal()
    count = db.query(database_models.Product).count()
    if count == 0:
        try:
            for product in products:
                db.add(database_models.Product(**product.model_dump()))
            db.commit()
        
        finally:
            db.close()

init_db() 


@app.get("/products")

def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        return db_product
    return("Product not found")

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return(product) 

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        db_product.name = updated_product.name
        db_product.description = updated_product.description
        db_product.price = updated_product.price
        db_product.quantity = updated_product.quantity  
        db.commit()
        return("Product updated successfully")
    return("Product not found")

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return("Product deleted successfully")
    return("Product not found")

