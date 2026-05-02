# Business Flow 🔄
> Because "I think I have enough stock" is not a business strategy.

Business Flow is a backend inventory and sales management system 
built specifically for Kenyan MSMEs — the mama mbogas, the hardware 
dukas, the mandazi kiosks — businesses that run the Kenyan economy 
but have been running on memory, exercise books, and optimism.

We are changing that. One duka at a time.

---

## The Problem

7.4 million MSMEs operate in Kenya. Most of them cannot answer 
four basic questions at the end of a business day:

- **The Stock Problem** — Do I have enough tomatoes, or am I 
  about to disappoint my best customer?
- **The Money Problem** — Was today actually profitable, or did 
  I just move money around?
- **The Supplier Problem** — How much should I order on Thursday, 
  and how do I know?
- **The Theft Problem** — Did my nephew pocket KSh 200, or am 
  I just paranoid?

Business Flow answers all four. Automatically. In real time.

---

## What It Does

- 📦 **Inventory tracking** — real stock levels, not estimates
- 💰 **Sales recording** — every transaction, timestamped and 
     attributed
- 📊 **Daily reports** — revenue, cost, gross profit, best seller
- ⚠️ **Low stock alerts** — before the customer asks, not after
- 🔐 **User authentication** — bcrypt-hashed, role-based access
- 💳 **Credit management** — who owes what, since when

---

## Architecture
Presentation Layer    →  Tkinter (desktop) / FastAPI (API)
Service Layer         →  Business rules and decisions
Model Layer           →  Database operations only
Database Layer        →  MySQL — the single source of truth

Think of it as a well-run shop:
- The **database** is the ledger — it only records facts
- The **models** are the cashier — they read and write the ledger
- The **services** are the manager — they make decisions
- The **interface** is the shop front — it is what you actually see

---

## Tech Stack

- Python 3.14
- MySQL 9.6
- bcrypt — password hashing
- mysql-connector-python — database bridge
- pytest — automated testing

---

## Project Structure
business_flow/
├── database/        # connection pool
├── models/          # database operations
├── services/        # business logic
├── utils/           # logging, validation
├── config.py        # configuration
├── main.py          # entry point
└── requirements.txt

---

## Setup

```bash
# Clone the repository
git clone https://bitbucket.org/yourusername/business-flow.git
cd business-flow

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your MySQL credentials

# Run
python main.py
```

---

## Status

**In active development.**

✅ Database schema — complete  
✅ Model layer — complete  
✅ Service layer — in progress  
✅ Reporting engine — complete  
⏳ Tkinter interface — next  
⏳ FastAPI migration — planned  
⏳ Multi-business support — planned  

---

## Vision

Business Flow is not just an inventory system.

It is the first step toward giving every small trader in Africa 
the same data visibility that large corporations take for granted.

A mama mboga with accurate stock data makes better orders.
Better orders mean less waste.
Less waste means more profit.
More profit means her children stay in school.

The data is not the product. The decision it enables is the product.

---

## Built By

Mike Kutola — developer, journalist, and someone who has watched 
too many good businesses fail because they could not answer 
simple questions about themselves.

Mombasa, Kenya 🇰🇪

[@Kutola_ on X](https://x.com/Kutola_)

---

*"Data is not information. Information is not knowledge. 
Knowledge is not wisdom."* — Clifford Stoll

We are building the bridge between data and wisdom. 
For the people who need it most.