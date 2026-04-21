from sqlalchemy import Column, String,Integer
from db.base import Base

class UserModel(Base):
    __tablename__ = "user"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String,nullable=False)
    email = Column(String,nullable=False)
    hashed_password = Column(String, nullable=False)