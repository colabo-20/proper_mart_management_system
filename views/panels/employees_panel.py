from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
from models.employee import EmployeeModel


class EmployeesPanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Employee ID", "Name", "Role", "Email"])
        layout.addWidget(self.table)
        self.model = EmployeeModel()
        self.refresh()

    def refresh(self):
        employees = self.model.list_all()
        self.table.setRowCount(0)
        for e in employees:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(e.get("employee_id", "")))
            self.table.setItem(row, 1, QTableWidgetItem(e.get("name", "")))
            self.table.setItem(row, 2, QTableWidgetItem(e.get("role", "")))
            self.table.setItem(row, 3, QTableWidgetItem(e.get("email", "")))
