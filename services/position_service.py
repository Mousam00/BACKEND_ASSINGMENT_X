from models.positionModel import PositionModel
from models.walletModel import WalletModel
from core.redis import redis_client
def get_portfolio(db, user_id: int):
    positions = db.query(PositionModel).filter(
        PositionModel.user_id == user_id
    ).all()

    wallet = db.query(WalletModel).filter(
        WalletModel.user_id == user_id
    ).first()

    portfolio_positions = []
    total_value = 0
    total_pnl = 0   

    for pos in positions:
        price = redis_client.get(f"price:{pos.symbol}")
        if price is None:
            continue

        price = float(price)

        value = price * pos.quantity
        pnl = (price - pos.average_price) * pos.quantity

        total_value += value
        total_pnl += pnl  


        portfolio_positions.append({
            "symbol": pos.symbol,
            "quantity": pos.quantity,
            "avg_price": pos.average_price,
            "current_price": price,
            "value": value,
            "pnl": pnl
        })
    wallet_balance = wallet.balance if wallet else 0 
    return {
        "user_id": user_id,
        "total_value": total_value + wallet.balance,
        "total_pnl": total_pnl,
        "positions": portfolio_positions,
        "wallet_balance": wallet.balance
    }