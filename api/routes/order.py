from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.deps import get_db, get_current_user
from services import order_service
from schemas.order import Order
router = APIRouter()

@router.post("/order")
async def place_order_route(
    data: Order,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user)
):
    order = await order_service.place_order(  
        db,
        user_id=user_id,   
        symbol=data.symbol,
        quantity=data.quantity,
        side=data.side
    )
    return order