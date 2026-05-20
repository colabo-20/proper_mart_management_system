from db.connection import get_db


def apply_validators():
    db = get_db()
    db.command(
        "collMod",
        "products",
        validator={
            "$jsonSchema": {
                "bsonType": "object",
                "required": ["barcode", "name", "price", "stock_quantity", "category"],
                "properties": {
                    "price": {"bsonType": "decimal", "minimum": 0},
                    "stock_quantity": {"bsonType": "int", "minimum": 0},
                    "barcode": {"bsonType": "string", "minLength": 4},
                },
            }
        },
    )
