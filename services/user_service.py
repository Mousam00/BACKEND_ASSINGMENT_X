from models.userModel import UserModel
from models.walletModel import WalletModel
from core.security import hash_password

INITIAL_BALANCE = 1_000_000

def create_user(db, name, email, password):
    user = UserModel(
        name=name,
        email=email,
        hashed_password=hash_password(password)
    )
    db.add(user)
    db.flush()

    wallet = WalletModel(
        user_id=user.id,
        balance=INITIAL_BALANCE
    )
    db.add(wallet)

    db.commit()
    db.refresh(user)

    return user