import uuid
from asyncio import sleep
from typing import Dict, List

from fastapi import APIRouter
from starlette.websockets import WebSocket, WebSocketDisconnect

from src.auction.schema import CreateLotSchema, CreateBidSchema
from src.auction.service import Service
from src.dependencies import UOW

auction_router = APIRouter(prefix="/lots", tags=["Auction"])
auction_service = Service()
connections: Dict[int, List[WebSocket]] = {}

@auction_router.post("")
async def auction_create(uow: UOW, auction_data: CreateLotSchema):
    return await Service.auction_create_service(uow, auction_data)


@auction_router.get(
    "",
)
async def get_lots(uow: UOW, limit: int = 20, offset: int = 0):
    return await Service.get_lots_service(uow, limit, offset)


@auction_router.post("/{lot_id}/bids")
async def bid_create(uow: UOW, lot_id: uuid.UUID, bid_data: CreateBidSchema):
    return await Service.bid_create_service(uow, lot_id, bid_data, connections=connections)



@auction_router.websocket("/ws/lots/{lot_id}")
async def lot_ws(websocket: WebSocket, lot_id: uuid.UUID):
    await websocket.accept()

    if lot_id not in connections:
        connections[lot_id] = []

    connections[lot_id].append(websocket)

    try:
        while True:
            await websocket.receive_text()
            await sleep(1)
    except WebSocketDisconnect:
        connections[lot_id].remove(websocket)
