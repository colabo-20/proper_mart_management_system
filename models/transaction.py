from bson import ObjectId
from bson.decimal128 import Decimal128
from datetime import datetime
from db.connection import get_db


class TransactionModel:
    def __init__(self):
        self.col = get_db().transactions

    def create(self, data):
        data["created_at"] = datetime.utcnow()
        data["updated_at"] = datetime.utcnow()
        return self.col.insert_one(data).inserted_id

    def daily_revenue_last_30_days(self, from_date):
        pipeline = [
            {"$match": {"created_at": {"$gte": from_date}, "payment_status": "Paid"}},
            {
                "$group": {
                    "_id": {"$dateToString": {"format": "%Y-%m-%d", "date": "$created_at"}},
                    "total_revenue": {"$sum": "$grand_total"},
                    "transaction_count": {"$sum": 1},
                    "avg_basket_size": {"$avg": "$grand_total"},
                }
            },
            {"$sort": {"_id": 1}},
        ]
        return list(self.col.aggregate(pipeline))
