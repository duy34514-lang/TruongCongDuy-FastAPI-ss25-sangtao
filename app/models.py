from sqlalchemy import Column, Integer, String

from app.database import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    driver_id = Column(Integer, nullable=True)
    status = Column(String(30), nullable=False, default="PENDING")
