from fastapi import APIRouter, HTTPException
from app.api.v1.products.schemas import ProductResponse

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

products = [
    {"id": 1, "name": "Laptop", "price": 55000, "stock": 10},
    {"id": 2, "name": "Keyboard", "price": 1500, "stock": 25}
]


@router.get("/", response_model=list[ProductResponse])
def get_products():
    return products


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )