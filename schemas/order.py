from pydantic import BaseModel

class Order(BaseModel):
    user_id : int
    symbol : str
    quantity : int
    side : str