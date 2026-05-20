from bson import Decimal128, ObjectId
from datetime import datetime
from db.connection import get_db


class ProductModel:
    def __init__(self):
        self.col = get_db().products

    def find_by_barcode(self, barcode):
        return self.col.find_one({"barcode": barcode, "is_active": True})

    def list_all(self, query=None):
        return list(self.col.find(query or {}))

    def create(self, data):
        data["created_at"] = datetime.utcnow()
        data["updated_at"] = datetime.utcnow()
        return self.col.insert_one(data).inserted_id

    def update(self, _id, data):
        data["updated_at"] = datetime.utcnow()
        return self.col.update_one({"_id": ObjectId(_id)}, {"$set": data})

    def delete(self, _id):
        return self.col.update_one({"_id": ObjectId(_id)}, {"$set": {"is_active": False}})

    def decrement_stock(self, product_id, quantity):
        return self.col.update_one({"_id": ObjectId(product_id)}, {"$inc": {"stock_quantity": -quantity}})
