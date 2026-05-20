from bson import ObjectId
from datetime import datetime
from db.connection import get_db


class SupplierModel:
    def __init__(self):
        self.col = get_db().suppliers

    def list_all(self, query=None):
        return list(self.col.find(query or {}))

    def create(self, data):
        data["created_at"] = datetime.utcnow()
        data["updated_at"] = datetime.utcnow()
        return self.col.insert_one(data).inserted_id
