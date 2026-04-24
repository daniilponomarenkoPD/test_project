import uuid

from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from starlette import status
from starlette.responses import JSONResponse

from src.auction.schema import CreateLotSchema, CreateBidSchema
from src.dependencies import UOW


class Service:
    @staticmethod
    async def get_lots_service(uow: UOW, limit: int, offset: int):
        async with uow:
            auction = await uow.auction.get_with_limit_offset(limit=limit, offset=offset, filter_by={})
            if auction is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Auction not found")
            return jsonable_encoder(auction[0])


    @staticmethod
    async def auction_create_service(uow: UOW, auction_data: CreateLotSchema):
        async with uow:
            await uow.auction.add(data=jsonable_encoder(auction_data))
            await uow.commit()
            return JSONResponse(status_code=status.HTTP_201_CREATED, content="OK")


    @staticmethod
    async def bid_create_service(uow: UOW, lot_id: uuid.UUID, bid_data: CreateBidSchema, connections):
        async with uow:
            lot = await uow.auction.find_by_id(element_id = lot_id)
            new_lot = {
                "id": lot.id,
                "lot_name": lot.lot_name,
                "amount": bid_data.amount,
                "type": lot.type,
                "bidder": bid_data.name
            }
            if bid_data.amount <= lot.amount:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Your bid must be higher then last")

            await uow.auction.edit(element_id=lot_id, data=new_lot)
            if lot_id in connections:
                for ws in connections[lot_id]:
                    await ws.send_json(jsonable_encoder(lot))
            await uow.commit()
        return JSONResponse(status_code=status.HTTP_200_OK, content="OK")
