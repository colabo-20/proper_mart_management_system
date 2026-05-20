from db.connection import get_db


def create_indexes():
    db = get_db()

    db.products.create_index("barcode", unique=True)
    db.customers.create_index("phone", unique=True)
    db.transactions.create_index("transaction_code", unique=True)

    db.products.create_index([("category", 1), ("sub_category", 1), ("price", -1)])
    db.transactions.create_index([("cashier_id", 1), ("created_at", -1)])
    db.transactions.create_index([("customer_id", 1), ("created_at", -1)])

    db.products.create_index("tags")
    db.customers.create_index("preferences")
    db.employees.create_index("permissions")

    db.products.create_index([("name", "text"), ("description", "text"), ("brand", "text")])

    db.branches.create_index([("geo_location", "2dsphere")])

    db.customers.create_index("loyalty_card_number", hashed=True)

    db.inventory_logs.create_index("logged_at", expireAfterSeconds=7776000)

    db.customers.create_index("email", sparse=True, unique=True)

    db.products.create_index(
        "stock_quantity",
        partialFilterExpression={"stock_quantity": {"$lt": 20}, "is_active": True},
    )

    db.employees.create_index([("email", 1), ("branch_id", 1)], unique=True)
