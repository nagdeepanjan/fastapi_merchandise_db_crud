from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import engine, Base, SessionLocal, get_db
import database_models
from sqlalchemy.orm import Session
#from dotenv import load_dotenv
#import os

#load_dotenv()
#FRONTEND_URL = os.getenv("FRONTEND_URL")
app= FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000", "*.netlify.app"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

# Create missing tables in DB
database_models.Base.metadata.create_all(engine)

products = [Product(id=1, name="Phone", price=5.00, quantity=10, description="My first product"),
            Product(id=2, name="Laptop", price=9.00, quantity=5, description="DELL Vostro Laptop"),
            Product(id=3, name="TV", price=87.00, quantity=1, description="Akai")
            ]
# This is run only if the table is empty.
def init_db():
    db = SessionLocal()
    count = db.query(database_models.Product).count()
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()
# End of initialization


@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return {"message": "Product not found"}

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, altered_product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = altered_product.name
        db_product.price = altered_product.price
        db_product.quantity = altered_product.quantity
        db_product.description = altered_product.description
        db.commit()
        return {"message": "Product updated!"}
    else:
        return {"message": "Product not found"}

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted!"}
    else:
        return {"message": "Product not found"}



