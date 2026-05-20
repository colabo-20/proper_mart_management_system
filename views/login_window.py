from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QLabel, QLineEdit,
                             QPushButton, QMessageBox)
from PyQt5.QtCore import Qt
from models.employee import EmployeeModel
from views.pos_window import POSWindow
from views.admin_window import AdminWindow
from db.connection import get_db
from datetime import datetime


class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mart Management System - Login")
        self.setFixedSize(600, 420)
        self.employee_model = EmployeeModel()

        container = QWidget()
        self.setCentralWidget(container)
        layout = QVBoxLayout(container)
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("STAR MART")
        title.setObjectName("Title")

        self.emp_id = QLineEdit()
        self.emp_id.setPlaceholderText("Employee ID")
        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)

        btn = QPushButton("SIGN IN")
        btn.clicked.connect(self.login)

        layout.addWidget(title)
        layout.addWidget(self.emp_id)
        layout.addWidget(self.password)
        layout.addWidget(btn)

    def login(self):
        emp_id = self.emp_id.text().strip()
        pwd = self.password.text().strip()

        user = self.employee_model.authenticate(emp_id, pwd)
        if not user:
            QMessageBox.critical(self, "Login Failed", "Invalid credentials")
            return

        # audit log
        get_db().audit_logs.insert_one({
            "action": "LOGIN",
            "performed_by": user["_id"],
            "target_collection": "employees",
            "target_id": user["_id"],
            "details": "User logged in",
            "ip_address": "127.0.0.1",
            "timestamp": datetime.utcnow(),
        })

        role = user.get("role")
        if role == "Cashier":
            self.pos = POSWindow(user)
            self.pos.show()
        else:
            self.admin = AdminWindow(user)
            self.admin.show()
        self.close()
