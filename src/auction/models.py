import uuid

from sqlalchemy import UUID, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.auction.schema import AuctionStatusEnum
from src.database import Base
from src.models import TimeStampMixin


class Auction(Base, TimeStampMixin):
    __tablename__ = "auction"

    id: Mapped[uuid.UUID] = mapped_column(UUID, rimaryp_key=True, default=uuid.uuid4, primary_key=True)
    lot_name: Mapped[str] = mapped_column(String, nullable=False)
    amount: Mapped[int] = mapped_column(Integer, nullable=False)
    type: Mapped[int] = mapped_column(String, nullable=False, default=AuctionStatusEnum.running)
    bidder: Mapped[str] = mapped_column(String, nullable=True)
