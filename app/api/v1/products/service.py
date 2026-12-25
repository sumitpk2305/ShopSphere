
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import Product
from app.api.v1.products.schemas import ProductCreate


def get_products(
    db: Session,
    min_price=None,
    max_price=None,
    skip=0,
    limit=10
):
    query = select(Product)

    if min_price is not None:
        query = query.where(Product.price >= min_price)

    if max_price is not None:
        query = query.where(Product.price <= max_price)

    query = query.offset(skip).limit(limit)

    return db.scalars(query).all()


def get_product_by_id(db: Session, product_id: int):
    return db.get(Product, product_id)


def create_product(db: Session, product_data: ProductCreate):
    new_product = Product(**product_data.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product
