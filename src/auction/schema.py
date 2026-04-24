from enum import StrEnum

from pydantic import BaseModel


class CreateLotSchema(BaseModel):
    lot_name: str
    amount: int


class CreateBidSchema(BaseModel):
    amount: int
    name: str


class AuctionStatusEnum(StrEnum):
    running = "running"
    ended = "ended"
