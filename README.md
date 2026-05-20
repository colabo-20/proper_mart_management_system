# Mart Management System

A full-featured PyQt5 + MongoDB (PyMongo) desktop POS and admin dashboard project.

## ✨ Features
- Professional black-themed UI with teal/amber accents
- POS scanner interface with real-time cart totals
- Receipt generator popup + .txt receipt saving
- Admin dashboard with Products/Customers/Employees/Suppliers/Reports/DB Stats panels
- MongoDB data model with validation, indexes, aggregation reports, MapReduce
- Seeder for 500+ products, 300+ customers, 5,000+ transactions

---

## ✅ Requirements
- Python 3.10+
- MongoDB running locally

Install dependencies:
```bash
pip install -r requirements.txt
```

Create `.env` file:
```
MONGO_URI=mongodb://localhost:27017/
DB_NAME=mart_db
```

---

## ▶️ Run the Seeder (one-time)
```bash
python seed_database.py
```

---

## ▶️ Run the App
```bash
python main.py
```

---

## Notes
- MongoDB Compass is **not** required.
- All operations use PyMongo directly.
- CAP theorem note: MongoDB is CP in most configurations.

---

## Default Roles
- Cashier → POS only
- Manager/Admin → POS + Admin Dashboard

---

## Folder Structure
See the project prompt for the full structure.
