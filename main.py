from fastapi import FastAPI, Depends
from models import product
from database import SessionLocal, engine
import db_models
from sqlalchemy.orm import Session

app=FastAPI()

db_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to the Python programming world!"

products=[
    product(id=1,name="Laptop",description="A high-performance laptop",price=999.99,quantity=10),
    product(id=2,name="Smartphone",description="A latest model smartphone",price=499.99,quantity=20)
]

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db=SessionLocal()
    count=db.query(db_models.Product).count()#to check how many records are there in the product table
    if count==0:
        for product in products:
            db.add(db_models.Product(**product.model_dump())) #to convert Product which is a Pydantic model to the product of mapping i.e. to db model
            # model_dump() gives dict and ** is used to unpack the dict i.e. key value pair
        db.commit()

init_db()

@app.get("/products")
def get_all_products(db:Session=Depends(get_db)):
    # db=SessionLocal()
    # db.query()
    db_products=db.query(db_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for prod in products:
        if prod.id==id:
            return prod
    return {"message":"product not found"}

@app.post("/product")
def add_product(product:product):
    products.append(product)
    return {"message":"product added successfully"}

@app.put("/product/{id}")
def update_product(id:int, product:product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=product
            return "product added successfully"
    return "no product found"

@app.delete("/product/{id}")
def delete_product(id:int):
    for i in range(len(products)):
        if(products[i].id==id):
            del products[i]
            return "product deleted successfully"
    return "no product found"