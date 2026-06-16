from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session

import crud
from database import Base, engine, get_db
from schema import ProductCreate, ProductResponse, PaginatedProducts


Base.metadata.create_all(bind=engine)

app = FastAPI()


def logger():
    print("API was called")


@app.post("/products", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    _: None = Depends(logger)
):
    return crud.create_product(db, product)


@app.get("/products", response_model=PaginatedProducts)
def get_products(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = None,
    category: str | None = None,
    db: Session = Depends(get_db),
    _: None = Depends(logger)
):
    return crud.get_products(db, page, size, search, category)


@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
    _: None = Depends(logger)
):
    product = crud.get_product(db, product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product