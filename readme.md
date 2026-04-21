# 🚀 Trading Backend System (FastAPI + Redis)

## 📌 Overview

This project is a backend system for a **real-time trading platform** built using FastAPI.
It supports user authentication, wallet management, order execution, and live portfolio tracking using Redis (Valkey) for price data.

---

## ⚙️ Tech Stack

* **Backend:** FastAPI
* **Database:** PostgreSQL (via SQLAlchemy ORM)
* **Cache / Realtime Price Engine:** Redis (Valkey)
* **Authentication:** JWT (JSON Web Tokens)
* **WebSocket:** Real-time order updates
* **Password Hashing:** bcrypt

---

## 🏗️ Architecture

### 1. Layered Structure

```
app/
├── api/routes        # API endpoints
├── services          # Business logic
├── models            # DB models (SQLAlchemy)
├── schemas           # Pydantic schemas
├── core              # Security, Redis, config
├── db                # DB session & setup
```

---

### 2. Flow of Order Execution

1. User sends order (`/order`)
2. JWT authentication validates user
3. Price is fetched from Redis:

   ```
   price:{symbol}
   ```
4. Business logic:

   * BUY → deduct wallet, update position
   * SELL → reduce position, add balance
5. Order stored in DB
6. WebSocket event triggered:

   ```
   order_executed
   ```

---

### 3. Portfolio Calculation

* Fetch all user positions
* Get live prices from Redis
* Compute:

  * Current Value
  * Profit & Loss (PnL)
  * Total Portfolio Value

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd app
```

---

### 2. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
```

---

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

If using zsh:

```bash
uv pip install "passlib[bcrypt]"
```

---

### 4. Start Redis (Valkey)

```bash
redis-server
```

---

### 5. Run FastAPI Server

```bash
uvicorn main:app --reload
```

---

### 6. API Docs

Open:

```
http://127.0.0.1:8000/docs
```

---

## 🔐 Authentication Flow

1. Register user → `/register`
2. Login → `/login`
3. Get JWT token
4. Use token in headers:

```
Authorization: Bearer <token>
```

---

## 📡 API Endpoints

### 🔑 Auth

* `POST /register` → Create user
* `POST /login` → Get JWT token

---

### 💰 Wallet

* Auto-created on registration
* Initial balance: `1,000,000`

---

### 📈 Orders

* `POST /order`

Example:

```json
{
  "symbol": "AAPL",
  "quantity": 10,
  "side": "buy"
}
```

---

### 📊 Portfolio

* `GET /portfolio`

Response:

```json
{
  "user_id": 1,
  "total_value": 1012000,
  "total_pnl": 12000,
  "wallet_balance": 900000,
  "positions": [
    {
      "symbol": "AAPL",
      "quantity": 10,
      "avg_price": 100,
      "current_price": 112,
      "value": 1120,
      "pnl": 120
    }
  ]
}
```

---

### 🔌 WebSocket

* `/ws/{user_id}`

Events:

```json
{
  "event": "order_executed",
  "symbol": "AAPL",
  "qty": 10,
  "price": 150,
  "status": "COMPLETED"
}
```

---

## 📮 Postman Collection

You can import endpoints manually or create a collection with:

* Auth
* Orders
* Portfolio

Suggested headers:

```
Content-Type: application/json
Authorization: Bearer <JWT>
```

---

## 🧠 Key Features

✅ JWT Authentication
✅ Real-time price via Redis
✅ Order execution engine
✅ Portfolio tracking with PnL
✅ WebSocket live updates
✅ Clean layered architecture

---

## 🚀 Future Improvements

* Order book (bid/ask system)
* Partial order fills
* Limit orders
* Docker support
* Rate limiting
* Deployment (AWS / GCP)

---

## 👨‍💻 Author

Built by Vibhav Pandey (mousam)
