from faker import Faker
from bson.decimal128 import Decimal128
from datetime import datetime, timedelta
import random
import bcrypt
from db.connection import get_db
from db.indexes import create_indexes
from db.validators import apply_validators

fake = Faker()


def seed():
    db = get_db()

    # Drop existing
    db.products.drop()
    db.customers.drop()
    db.transactions.drop()
    db.employees.drop()
    db.suppliers.drop()
    db.branches.drop()
    db.inventory_logs.drop()
    db.audit_logs.drop()

    # Suppliers
    suppliers = []
    for i in range(50):
        suppliers.append({
            "supplier_code": f"SUP-{i:03}",
            "name": fake.company(),
            "contact_person": fake.name(),
            "phone": fake.phone_number(),
            "email": fake.company_email(),
            "address": {"street": fake.street_address(), "city": fake.city(), "country": fake.country()},
            "categories_supplied": [random.choice(["Dairy", "Beverages", "Snacks", "Household"])],
            "payment_terms": "30 days",
            "last_delivery_date": datetime.utcnow() - timedelta(days=random.randint(0, 30)),
            "rating": random.randint(1, 5),
            "is_active": True,
        })
    supplier_ids = db.suppliers.insert_many(suppliers).inserted_ids

    # Products
    products = []
    for i in range(520):
        price = round(random.uniform(10, 500), 2)
        products.append({
            "barcode": f"{random.randint(100000,999999)}{i}",
            "name": fake.word().title() + " " + fake.word().title(),
            "category": random.choice(["Dairy", "Beverages", "Snacks", "Household", "Fruits", "Veggies"]),
            "sub_category": fake.word(),
            "brand": fake.company(),
            "description": fake.sentence(),
            "price": Decimal128(str(price)),
            "cost_price": Decimal128(str(price * 0.6)),
            "discount_percent": random.choice([0, 5, 10, 15]),
            "tax_rate": 17,
            "stock_quantity": random.randint(10, 200),
            "reorder_level": 20,
            "unit": random.choice(["pcs", "kg", "litre"]),
            "supplier_id": random.choice(supplier_ids),
            "images": [],
            "tags": [fake.word(), fake.word()],
            "is_active": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "location": {"aisle": str(random.randint(1, 10)), "shelf": "A", "bin": "1"},
        })
    product_ids = db.products.insert_many(products).inserted_ids

    # Customers
    customers = []
    tiers = ["Bronze", "Silver", "Gold", "Platinum"]
    for i in range(320):
        customers.append({
            "name": fake.name(),
            "phone": fake.phone_number(),
            "email": fake.email(),
            "cnic": fake.ssn(),
            "loyalty_card_number": f"LC-{random.randint(10000,99999)}",
            "loyalty_tier": random.choice(tiers),
            "loyalty_points": random.randint(0, 2000),
            "address": {"street": fake.street_address(), "city": fake.city(), "zip": fake.postcode()},
            "preferences": [random.choice(["Dairy", "Snacks", "Beverages"])],
            "transaction_ids": [],
            "total_spent": Decimal128(str(random.uniform(1000, 50000))),
            "member_since": datetime.utcnow() - timedelta(days=random.randint(30, 1000)),
            "is_active": True,
        })
    customer_ids = db.customers.insert_many(customers).inserted_ids

    # Employees
    employees = []
    roles = ["Admin", "Manager", "Cashier"]
    for i in range(10):
        password_hash = bcrypt.hashpw("password123".encode(), bcrypt.gensalt()).decode()
        employees.append({
            "employee_id": f"EMP-{i:03}",
            "name": fake.name(),
            "role": roles[i % 3],
            "email": fake.email(),
            "phone": fake.phone_number(),
            "password_hash": password_hash,
            "salary": Decimal128(str(random.uniform(20000, 80000))),
            "shift": random.choice(["Morning", "Evening", "Night"]),
            "branch_id": None,
            "permissions": ["pos_access", "admin_access"],
            "hire_date": datetime.utcnow() - timedelta(days=random.randint(30, 2000)),
            "is_active": True,
        })
    employee_ids = db.employees.insert_many(employees).inserted_ids

    # Transactions
    transactions = []
    for i in range(5000):
        items = []
        for _ in range(random.randint(1, 5)):
            prod = random.choice(products)
            qty = random.randint(1, 4)
            line_total = float(prod["price"].to_decimal()) * qty
            items.append({
                "product_id": random.choice(product_ids),
                "barcode": prod["barcode"],
                "name": prod["name"],
                "category": prod["category"],
                "quantity": qty,
                "unit_price": prod["price"],
                "discount_percent": prod["discount_percent"],
                "line_total": Decimal128(str(line_total)),
            })
        subtotal = sum(float(i["line_total"].to_decimal()) for i in items)
        tax = subtotal * 0.17
        grand = subtotal + tax
        created_at = datetime.utcnow() - timedelta(days=random.randint(0, 365))
        transactions.append({
            "transaction_code": f"TXN-{created_at.strftime('%Y%m%d')}-{i:05}",
            "cashier_id": random.choice(employee_ids),
            "customer_id": random.choice(customer_ids),
            "branch_id": None,
            "items": items,
            "subtotal": Decimal128(str(subtotal)),
            "tax_amount": Decimal128(str(tax)),
            "discount_total": Decimal128("0"),
            "grand_total": Decimal128(str(grand)),
            "payment_method": random.choice(["Cash", "Card", "Wallet"]),
            "payment_status": "Paid",
            "loyalty_points_earned": int(grand // 20),
            "created_at": created_at,
            "updated_at": created_at,
        })
    db.transactions.insert_many(transactions)

    create_indexes()
    apply_validators()


if __name__ == "__main__":
    seed()
    print("Database seeded successfully")
