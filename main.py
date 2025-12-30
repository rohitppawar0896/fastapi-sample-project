from fastapi import FastAPI

from models import product

app = FastAPI()

products = [
    product(id=1, name="Mobile", description="Budget friendly Phone",
            price=4999, quantity=10),
    product(id=2, name="Laptop", description="Gaming Laptop",
            price=12989, quantity=5),
]


@app.get("/")
def greet():
    return "Welcome to home page"


@app.get("/products")
def all_products():
    return products


@app.get("/products/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product

    return "Product Not found"


@app.post("/products")
def add_product(product: product):
    products.append(product)
    return product


@app.put("/products")
def update_product(id: int, product: product):
    for p in range(len(products)):
        if products[p].id == id:
            products[p] = product
            return "Product Updated"

    return "Product not found"


@app.delete("/products")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product deleted"

    return "Product not found"
