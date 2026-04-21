from sqlalchemy import Column, String, Integer, Float,ForeignKey, UniqueConstraint
from db.base import Base

class PositionModel(Base):
    __tablename__ = "position"

    id= Column(Integer,primary_key=True, index=True)
    user_id= Column(Integer,ForeignKey('user.id'),nullable=False)
    symbol = Column(String,nullable=False)
    quantity = Column(Integer,nullable=False)
    average_price= Column(Float,nullable=False)
    
    __table_args__ = (
        UniqueConstraint("user_id", "symbol"),
    )