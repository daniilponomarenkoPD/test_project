from fastapi import APIRouter

from src.auction.router import auction_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auction_router)
