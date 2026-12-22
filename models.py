from pydantic import BaseModel

class Product(BaseModel):
    # When using Pydantic, constructor is no longer needed.
    # def __init__(self, id: int,  name: str, quantity: int, description: str, price: float):
    #     self.id = id
    #     self.name = name
    #     self.quantity = quantity
    #     self.description = description
    #     self.price = price

    id: int
    name: str
    description: str
    price: float
    quantity: int

