from fastapi import FastAPI
from app.api.v1.router import api_router

app = FastAPI(
    title="ShopSphere API",
    description="E-commerce backend built with FastAPI",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to ShopSphere API"}


app.include_router(api_router, prefix="/api/v1")