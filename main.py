from fastapi import FastAPI
from contextlib import asynccontextmanager
from db.base import Base
from db.session import engine
import models
from core.redis import redis_client
import asyncio
from services.price_updater import  update_prices
from api.routes import order, user, auth, portfolio

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    # start background price updater
    asyncio.create_task(update_prices())

    yield

    # shutdown (optional)
    print("App shutting down")

app = FastAPI(lifespan=lifespan)


redis_client.set("test_key", "working")
print(redis_client.get("test_key"))

app.include_router(order.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(portfolio.router)

@app.get("/")
def check_db_connection():
    try:
        with engine.connect() as connection:
            from sqlalchemy import text

            connection.execute(text("SELECT 1"))
            return("Database connection successful!")
    except Exception as e:
        return(f"Database connection failed: {e}")
    
@app.get("/price/{symbol}")
def get_price(symbol: str):
    price = redis_client.get(f"price:{symbol}")
    return {"symbol": symbol, "price": price}

