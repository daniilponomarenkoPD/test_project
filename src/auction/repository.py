from src.auction.models import Auction
from src.repository import SQLRepository


class AuctionRepository(SQLRepository):
    model = Auction
