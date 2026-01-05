# 📈 Trading API Wrapper SDK

**Design & Implement SDK for Trading APIs – Bajaj Broking**

---

## 👤 About This Submission 

I developed this project as part of the **Bajaj Broking – Design & Implement SDK for Trading APIs assignment**.

The goal of this implementation is to demonstrate my understanding of:

- **Backend system design**
- **RESTful API development**
- **Core trading domain concepts**
- **Clean code structure and testing practices**

This project simulates a simplified trading backend similar to an online stock broking platform and provides a **Python-based SDK wrapper** over REST APIs.

> **Note:** No real market or live broker integration is used — the focus is strictly on **design, structure, and workflow simulation**, as required by the assignment.

---

## 🎯 Objective of the Assignment

The objective of this assignment was to:

- Design **REST APIs** for a trading platform
- Implement **core trading workflows:**
  - Instruments
  - Orders
  - Trades
  - Portfolio
- Build a **wrapper SDK** around the APIs
- Handle **validations, errors, and edge cases**
- Provide **clean documentation and test coverage**

---

## 🏗️ System Overview

The system is designed using a **layered architecture**:

### 1️⃣ Trading Backend (FastAPI)

- Exposes REST APIs for trading operations
- Uses **SQLite** for lightweight persistence
- Implements **logging** and **centralized exception handling**

### 2️⃣ Wrapper SDK (Python)

- Abstracts REST API calls
- Provides method-based access
- Mimics real broker SDK usage

---

## 🔁 Trading Workflow Implemented

1. **Fetch available instruments**
2. **Place BUY / SELL orders**
3. **Validate order details**
4. **Execute orders immediately** (simulation)
5. **Generate trades**
6. **Update portfolio holdings**
7. **Fetch order status, trades, and portfolio**

---

## 🧩 Functional Features Implemented

### ✔ Instrument APIs

- Fetch list of tradable instruments
- **Fields:**
  - `symbol`
  - `exchange`
  - `instrument_type`
  - `last_traded_price`

### ✔ Order Management APIs

- Place **BUY / SELL** orders
- **Supported order styles:**
  - `MARKET`
  - `LIMIT`
- **Validations:**
  - Quantity > 0
  - Price mandatory for LIMIT orders
- **Order states:**
  - `PLACED`
  - `EXECUTED`

### ✔ Trade APIs

- Fetch executed trades
- Trades created after successful order execution

### ✔ Portfolio APIs

- Fetch current portfolio holdings
- **Fields:**
  - `symbol`
  - `quantity`
  - `averagePrice`
  - `currentValue`

---

## ⚙️ Non-Functional Features

- RESTful API design
- Clean code structure
- Centralized exception handling
- Structured logging
- SQLite database
- Dockerized setup
- Unit tests using **Pytest**
- Swagger / OpenAPI documentation

---

## 🛠️ Technology Stack Used

| Layer | Technology |
|-------|------------|
| **Backend** | Python 3, FastAPI |
| **Database** | SQLite |
| **ORM** | SQLAlchemy |
| **SDK** | Python (requests) |
| **Testing** | Pytest |
| **API Docs** | Swagger (OpenAPI) |
| **Deployment** | Docker |

---

## 📁 Project Structure

```
trading-sdk/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── logger.py
│   ├── exceptions.py
│   └── routes/
│       ├── instruments.py
│       ├── orders.py
│       ├── trades.py
│       └── portfolio.py
│
├── sdk/
│   └── trading_sdk.py
│
├── tests/
│   ├── conftest.py
│   ├── test_instruments.py
│   ├── test_orders.py
│   ├── test_trades.py
│   └── test_portfolio.py
│
├── screenshots/
│   ├(Images)
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── trading.db
└── README.md
```

---

## ▶️ Setup and Run Instructions

### 🔹 Prerequisites

- **Python 3.10+**
- **pip**
- **Docker** 

---

### 🔹 Run Locally (Without Docker)

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Access:**
- **API Base URL:** `http://127.0.0.1:8000`
- **Swagger UI:** `http://127.0.0.1:8000/docs`

---

### 🔹 Run Using Docker

```bash
docker build -t trading-sdk .
docker run -p 8000:8000 trading-sdk
```

**OR**

```bash
docker-compose up --build
```

---

## 🔗 API Details

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/instruments` | Fetch instruments |
| `POST` | `/api/v1/orders` | Place order |
| `GET` | `/api/v1/orders/{id}` | Fetch order status |
| `GET` | `/api/v1/trades` | Fetch trades |
| `GET` | `/api/v1/portfolio` | Fetch portfolio |

---

## 📸 API Screenshots & Workflow Demonstration

To demonstrate the working of APIs, I have captured **Swagger UI screenshots** showing request and response for each major workflow.

### Sample request/response screenshots
<p align="center">
  <img src="screenshots/image1.png" alt="Fetch Instruments API" width="700"/>
</p>

---

<p align="center">
  <img src="screenshots/image0.png" alt="Place Order API" width="700"/>
</p>

---

<p align="center">
  <img src="screenshots/image2.png" alt="Order Status API" width="700"/>
</p>

---

<p align="center">
  <img src="screenshots/image3.png" alt="Fetch Trades API" width="700"/>
</p>

---

<p align="center">
  <img src="screenshots/image4.png" alt="Fetch Portfolio API" width="700"/>
</p>

---

<p align="center">
  <img src="screenshots/image5.png" alt="Fetch Portfolio API" width="700"/>
</p>

---

<p align="center">
  <img src="screenshots/imageORDER1.png" alt="Fetch Portfolio API" width="700"/>
</p>
---

<p align="center">
  <img src="screenshots/imageORDER2.png" alt="Fetch Portfolio API" width="700"/>
</p>

---

<p align="center">
  <img src="screenshots/image6.png" alt="Fetch Portfolio API" width="700"/>
</p>
---

<p align="center">
  <img src="screenshots/imageDB.png" alt="Fetch Portfolio API" width="700"/>
</p>

---


---

## 🧪 Unit Testing

Unit tests are implemented using **Pytest** and cover:

- Instrument APIs
- Order placement & validation
- Trade generation
- Portfolio updates

**Run tests:**

```bash
pytest
```

✔ **All tests pass successfully**
---

<p align="center">
  <img src="screenshots/imageUNIT TEST.png" alt="Fetch Portfolio API" width="700"/>
</p>

---

## 📦 Wrapper SDK Usage Example

```python
from sdk.trading_sdk import TradingSDK

# Initialize SDK
sdk = TradingSDK("http://127.0.0.1:8000")

# Fetch instruments
sdk.get_instruments()

# Place order
sdk.place_order("TCS", "BUY", "MARKET", 10)

# Get portfolio
sdk.get_portfolio()
```

---

## ⚠️ Assumptions Made During Implementation

To keep the solution aligned with the assignment scope, I made the following assumptions:

1. **Single hardcoded user** (authentication mocked)
2. **Immediate execution** for MARKET and LIMIT orders
3. **Static instrument prices**
4. **No real market or broker integration**
5. **SQLite** used as lightweight database
6. **No order matching engine** implemented

---

## ✅ Conclusion

This project fulfills all **functional and non-functional requirements** specified in the Bajaj Broking assignment.

It focuses on **clarity, correctness, clean design, and realistic backend workflows**, rather than production trading integration.

**Thank you for reviewing my submission.**

---

## 📧 Contact

**Harsh Raj**  
📧 Email: rajharsh71018@gmail.com  
🔗 LinkedIn: [linkedin.com/in/harsh-raj-4b803125a](https://www.linkedin.com/in/harsh-raj-4b803125a/)  
💻 GitHub: [github.com/Harshraj7718](https://github.com/Harshraj7718)


---

**⭐ If you found this project useful, please consider giving it a star on GitHub!**