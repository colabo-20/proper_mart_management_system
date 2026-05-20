from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
from models.customer import CustomerModel


class CustomersPanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Name", "Phone", "Tier", "Points"])
        layout.addWidget(self.table)
        self.model = CustomerModel()
        self.refresh()

    def refresh(self):
        customers = self.model.list_all()
        self.table.setRowCount(0)
        for c in customers:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(c.get("name", "")))
            self.table.setItem(row, 1, QTableWidgetItem(c.get("phone", "")))
            self.table.setItem(row, 2, QTableWidgetItem(c.get("loyalty_tier", "")))
            self.table.setItem(row, 3, QTableWidgetItem(str(c.get("loyalty_points", 0))))
