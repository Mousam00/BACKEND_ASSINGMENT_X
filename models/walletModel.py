from sqlalchemy import Column, String, Integer, Float, ForeignKey
from db.base import Base


class WalletModel(Base):
    __tablename__ = "wallet"

    id= Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,ForeignKey("user.id"), nullable=False)
    balance= Column(Float, nullable=False, default=1000000.0)