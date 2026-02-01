from fastapi import APIRouter
from app.api.routes import hello_world, books

api_router = APIRouter()
api_router.include_router(hello_world.router)
api_router.include_router(books.router)