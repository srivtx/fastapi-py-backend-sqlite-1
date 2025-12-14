from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models.order import OrderCreate
from app.db.dependencies import get_db
from app.db.repository import OrderRepository

router = APIRouter()

@router.get("/")
def list_orders(db: Session = Depends(get_db)):
    repo = OrderRepository(db)
    return repo.list()

@router.post("/")
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):
    repo = OrderRepository(db)
    return repo.add(order)
