from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import product
from database_config import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins="http://localhost:3000",
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)

products = [
    product(id=1, name="Mobile", description="Budget friendly Phone",
            price=4999, quantity=10),
    product(id=2, name="Laptop", description="Gaming Laptop",
            price=12989, quantity=5),
]


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = session()

    count = db.query(database_models.product).count

    if count == 0:
        for product in products:
            db.add(database_models.product(**product.model_dump()))
        db.commit()


init_db()


@app.get("/")
def greet():
    return "Welcome to home page"

# get all products


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.product).all()
    return db_products

# get product by id


@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.product).filter(
        database_models.product.id == id).first()
    if db_product:
        return db_product
    return "Product Not found"

# add product


@app.post("/products")
def add_product(product: product, db: Session = Depends(get_db)):
    db.add(database_models.product(**product.model_dump()))
    db.commit()
    return product


@app.put("/products/{id}")
def update_product(id: int, product: product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.product).filter(
        database_models.product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated"
    else:
        return "Product not found"


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.product).filter(
        database_models.product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted"
    return "Product not found"
