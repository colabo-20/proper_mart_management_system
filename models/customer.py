from bson import ObjectId
from datetime import datetime
from db.connection import get_db


class CustomerModel:
    def __init__(self):
        self.col = get_db().customers

    def find_by_phone_or_card(self, value):
        return self.col.find_one({"$or": [{"phone": value}, {"loyalty_card_number": value}]})

    def list_all(self, query=None):
        return list(self.col.find(query or {}))

    def add_transaction(self, customer_id, txn_id, points):
        return self.col.update_one(
            {"_id": ObjectId(customer_id)},
            {
                "$push": {"transaction_ids": txn_id},
                "$inc": {"loyalty_points": points},
                "$set": {"updated_at": datetime.utcnow()},
            },
        )
