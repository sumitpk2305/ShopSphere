from fastapi import FastAPI
from app.api.v1.router import api_router
from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
import logging

app = FastAPI(
    title="ShopSphere API",
    description="E-commerce backend built with FastAPI",
    version="1.0.0"
)
logger = logging.getLogger(__name__)


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(
    request: Request,
    exc: SQLAlchemyError
):
    logger.error("Database operation failed", exc_info=exc)

    return JSONResponse(
        status_code=500,
        content={"detail": "Database operation failed"}
    )


@app.get("/")
def root():
    return {"message": "Welcome to ShopSphere API"}


app.include_router(api_router, prefix="/api/v1")