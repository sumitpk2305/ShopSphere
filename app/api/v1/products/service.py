
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.models.product import Product
from app.api.v1.products.schemas import (
    ProductCreate,
    ProductUpdate
)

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

    try:
        db.add(new_product)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(new_product)

    return new_product

def update_product(
    db: Session,
    product_id: int,
    product_data: ProductUpdate
):
    product = db.get(Product, product_id)

    if product is None:
        return None

    product.name = product_data.name
    product.price = product_data.price
    product.stock = product_data.stock

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(product)

    return product
def delete_product(db: Session, product_id: int):
    product = db.get(Product, product_id)

    if product is None:
        return False

    try:
        db.delete(product)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    return True