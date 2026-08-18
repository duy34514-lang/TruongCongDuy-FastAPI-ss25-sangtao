from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.middleware.rbac import RBACMiddleware
from app.routers.orders import router as orders_router

# Import models so SQLAlchemy knows about them before create_all.
from app import models  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FlashMove RBAC API", version="1.0.0")

ALLOWED_ORIGINS = [
    "https://driver.flashmove.io",
    "https://hub.flashmove.io",
]

# CORS is configured explicitly: no wildcard origin.
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["Content-Type", "X-Role-Identity"],
)

# Custom authorization middleware.
app.add_middleware(RBACMiddleware)

app.include_router(orders_router)
