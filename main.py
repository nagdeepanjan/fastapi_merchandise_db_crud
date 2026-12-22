from fastapi import FastAPI
from models import Product

app= FastAPI()

products = [Product(id=1, name="Phone", price=5.00, quantity=10, description="My first product"),
            Product(id=2, name="Laptop", price=9.00, quantity=5, description="DELL Vostro Laptop"),
            Product(id=3, name="TV", price=87.00, quantity=1, description="Akai")
            ]

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/products")
def get_all_products():
    return products

@app.get("/products/{id}")
def get_product(id: int):
    for product in products:
        if product.id == id:
            return product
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



