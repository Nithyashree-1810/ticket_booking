# Ticket Booking API

A FastAPI-based backend for an event ticket booking platform with users, events, venues, seats, bookings, and payments.

## 🚀 Features

- JWT-based authentication
- Role-based access (admin / customer)
- Event and venue management
- Seat management
- Ticket booking system
- Payment workflow
- Async SQLAlchemy + PostgreSQL
- Centralized exception handling
- CORS, logging, and rate limiting middleware

---

## 📦 Tech Stack

- **FastAPI**
- **Uvicorn**
- **SQLAlchemy (Async)**
- **PostgreSQL**
- **Alembic**
- **HTTPX (for tests)**
- **Pytest**

---

## 📁 Project Structure

# Ticket Booking API

A FastAPI-based backend for an event ticket booking platform with users, events, venues, seats, bookings, and payments.

## 🚀 Features

- JWT-based authentication
- Role-based access (admin / customer)
- Event and venue management
- Seat management
- Ticket booking system
- Payment workflow
- Async SQLAlchemy + PostgreSQL
- Centralized exception handling
- CORS, logging, and rate limiting middleware

---

## 📦 Tech Stack

- **FastAPI**
- **Uvicorn**
- **SQLAlchemy (Async)**
- **PostgreSQL**
- **Alembic**
- **HTTPX (for tests)**
- **Pytest**

---

## 📁 Project Structure

app/
├── api/
├── core/
├── middleware/
├── models/
├── schemas/
├── services/
├── exceptions/
└── main.py

tests/
├── test_auth.py
├── test_events.py
├── test_booking.py
├── test_seats.py
├── test_payments.py
└── conftest.py


---

## ⚙️ Setup Instructions

### 1️⃣ Install dependencies

pip install -r requirements.


### 2️⃣ Run database migrations

alembic upgrade head


### 3️⃣ Start the server

uvicorn app.main:app --reload

API will run at:

http://127.0.0.1:8000


---

## 🧪 Running Tests

pytest -q


---

## 🗄 Environment Variables

Create `.env` file:


DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/ticketdb
SECRET_KEY=your_secret_key
ACCESS_TOKEN_EXPIRE_MINUTES=60
ALGORITHM=HS256


---

## 📌 License

This project is for educational and development use.

---

## 🤝 Contributing

Feel free to fork the repository and submit PRs.

---

## 👤 Author

Developed by **Nithya Shree**.