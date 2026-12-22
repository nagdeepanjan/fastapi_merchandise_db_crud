from fastapi import Depends, FastAPI
from models import Product
from database import engine, Base, SessionLocal
import database_models
from sqlalchemy.orm import Session

app= FastAPI()

# Create missing tables in DB
database_models.Base.metadata.create_all(engine)

products = [Product(id=1, name="Phone", price=5.00, quantity=10, description="My first product"),
            Product(id=2, name="Laptop", price=9.00, quantity=5, description="DELL Vostro Laptop"),
            Product(id=3, name="TV", price=87.00, quantity=1, description="Akai")
            ]
# This is run only if the table is empty.

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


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
def add_product(product: Product):
    if any(product.id == p.id for p in products):
        return {"message": "Product already exists!"}
    products.append(product)
    return product

@app.put("/products/{id}")
def update_product(id: int, altered_product: Product):
    for p in products:
        if p.id == id:
            p.name = altered_product.name
            p.price = altered_product.price
            p.quantity = altered_product.quantity
            p.description = altered_product.description
            return altered_product
    return {"message": "Product not found"}

@app.delete("/products/{id}")
def delete_product(id: int):
    for p in products:
        if p.id == id:
            products.remove(p)
            return {"message": "Product deleted!"}
    return {"message": "Product not found"}



