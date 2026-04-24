import datetime

from sqlalchemy import Column, DateTime


class TimeStampMixin:
    created_at = Column(DateTime, default=datetime.datetime.now)
    updated_at = Column(DateTime, default=datetime.datetime.now)

    @staticmethod
    def _updated_at(mapper, connection, target):
        target.updated_at = datetime.datetime.now(datetime.UTC)
