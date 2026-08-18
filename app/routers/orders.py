from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Order
from app.schemas import AssignOrderRequest, OrderStatusRequest

router = APIRouter(prefix="/api/v1/orders", tags=["Orders"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/assign")
def assign_order(payload: AssignOrderRequest, db: Session = Depends(get_db)):
    order = db.get(Order, payload.order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    order.driver_id = payload.driver_id
    order.status = "ASSIGNED"

    db.commit()
    db.refresh(order)

    return {
        "status": "Success",
        "message": "Order assigned successfully",
        "data": {
            "order_id": order.id,
            "driver_id": order.driver_id,
            "status": order.status,
        },
    }


@router.patch("/status")
def update_order_status(
    payload: OrderStatusRequest,
    db: Session = Depends(get_db),
):
    order = db.get(Order, payload.order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = payload.status

    db.commit()
    db.refresh(order)

    return {
        "status": "Success",
        "message": "Order status updated",
        "data": {
            "order_id": order.id,
            "driver_id": order.driver_id,
            "status": order.status,
        },
    }


@router.get("/track")
def track_order(order_id: int, db: Session = Depends(get_db)):
    order = db.get(Order, order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return {
        "status": "Success",
        "data": {
            "order_id": order.id,
            "driver_id": order.driver_id,
            "status": order.status,
        },
    }
