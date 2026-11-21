from fastapi import FastAPI, HTTPException
from mocdata import products

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/contacts")
def contacts():
    return {"message": "You can connect with me anytime!"}


@app.get("/email")
def email():
    return {"message": "You can send me an email"}


@app.get("/products")
def get_products():
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for oneProduct in products:
        if oneProduct.get("id") == product_id:
            return oneProduct

    raise HTTPException(
        status_code=404,
        detail="Product not found",
    )
