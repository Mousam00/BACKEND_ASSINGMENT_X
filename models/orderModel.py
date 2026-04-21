from sqlalchemy import Column, String, Integer,ForeignKey
from db.base import Base
from datetime import datetime
class OrderModel(Base):
    __tablename__ = "order"

    id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey('user.id'), nullable=False)
    symbol = Column(String, nullable=False)
    quantity = Column(Integer,nullable=False)
    side= Column(String, nullable=False) #buy or sell
    status = Column(String, nullable=False, default="COMPLETED")
    created_at = Column(String,nullable=False, default=datetime.now())

