from sqlalchemy.orm import Session
from models.userModel import UserModel
from models.positionModel import PositionModel
from models.orderModel import OrderModel
from models.walletModel import WalletModel
from core.redis import redis_client
from services.websocket_manager import manager

async def place_order(db: Session,user_id: int, symbol: str, quantity: int, side: str):
    # get price from redis 
    price = redis_client.get(f"price:{symbol}")
    if price is None:
        raise ValueError(f"Price for sysbol {symbol} not found")
    price = float(price)
    amount = price * quantity

    #start DB transaction 
    try:
        wallet_obj= db.query(WalletModel).filter(WalletModel.user_id == user_id).first()
        if not wallet_obj:
            raise ValueError("wallet no found for the user")

        if side.lower() == "buy":
            # check balance
            if wallet_obj.balance < amount :
                raise ValueError("Insufficient balance")
            # deduct balance
            wallet_obj.balance -= amount

            position = db.query(PositionModel).filter(
                PositionModel.user_id == user_id,
                PositionModel.symbol == symbol
            ).first()

            if position:
                total_quantity = position.quantity + quantity
                new_avg=((position.quantity * position.average_price ) + (quantity * price)) / total_quantity
                position.quantity = total_quantity
                position.average_price = new_avg
            else:
                position = PositionModel(
                    user_id=user_id,
                    symbol=symbol,
                    quantity=quantity,
                    average_price=price
                )
                db.add(position)

        elif side.lower() == "sell":
            # check position
            position = db.query(PositionModel).filter(PositionModel.user_id == user_id, PositionModel.symbol == symbol).first()
            if not position or position.quantity < quantity:
                raise ValueError("Insufficient quantity to sell")
            # reduce position 
            position.quantity -= quantity

            # add balance
            wallet_obj.balance += amount

            if position.quantity == 0:
                db.delete(position)
        order = OrderModel(
            user_id = user_id,
            symbol = symbol,
            quantity = quantity,
            side = side,
            status = "COMPLETED"
        )
        db.add(order)
        db.commit()
        db.refresh(order)

        import asyncio

        asyncio.create_task(
            manager.send_message(
                user_id,
                {
                    "event": "order_executed",
                    "symbol": symbol,
                    "qty": quantity,
                    "price": price,
                    "status": "COMPLETED"
                }
            )
        )

        return order
    except Exception as e:
        db.rollback()
        raise e

    