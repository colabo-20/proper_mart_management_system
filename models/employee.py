import bcrypt
from bson import ObjectId
from datetime import datetime
from db.connection import get_db


class EmployeeModel:
    def __init__(self):
        self.col = get_db().employees

    def authenticate(self, employee_id, password):
        user = self.col.find_one({"employee_id": employee_id, "is_active": True})
        if not user:
            return None
        if bcrypt.checkpw(password.encode(), user["password_hash"].encode()):
            return user
        return None

    def list_all(self, query=None):
        return list(self.col.find(query or {}))
