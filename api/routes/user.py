from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from db.deps import get_db
from schemas.user import UserCreate
from services import user_service

router = APIRouter()


@router.post("/users")
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    user = user_service.create_user(
        db=db,
        name=data.name,
        email=data.email,
        password=data.password
    )
    return user