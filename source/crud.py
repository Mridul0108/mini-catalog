from sqlalchemy.orm import Session

from model import Product
from schema import ProductCreate


def create_product(db: Session, product: ProductCreate):
    db_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        category=product.category,
        stock=product.stock
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


def get_product(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()


def get_products(
    db: Session,
    page: int,
    size: int,
    search: str = None,
    category: str = None
):
    query = db.query(Product)

    if search:
        query = query.filter(Product.name.contains(search))

    if category:
        query = query.filter(Product.category == category)

    total = query.count()

    products = (
        query
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    return {
        "page": page,
        "size": size,
        "total": total,
        "total_pages": (total + size - 1) // size,
        "data": products
    }