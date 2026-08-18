from typing import Literal

from pydantic import BaseModel, Field


class AssignOrderRequest(BaseModel):
    order_id: int = Field(gt=0)
    driver_id: int = Field(gt=0)


class OrderStatusRequest(BaseModel):
    order_id: int = Field(gt=0)
    status: Literal["PICKING_UP", "DELIVERED"]
