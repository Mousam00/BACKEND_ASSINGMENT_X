from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.deps import get_db, get_current_user
from services.position_service import get_portfolio


router = APIRouter()
@router.get("/portfolio")
def get_portfolio_route(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user)
):
    return get_portfolio(db, user_id)