from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
from models.supplier import SupplierModel


class SuppliersPanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Code", "Name", "Phone", "Last Delivery"])
        layout.addWidget(self.table)
        self.model = SupplierModel()
        self.refresh()

    def refresh(self):
        suppliers = self.model.list_all()
        self.table.setRowCount(0)
        for s in suppliers:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(s.get("supplier_code", "")))
            self.table.setItem(row, 1, QTableWidgetItem(s.get("name", "")))
            self.table.setItem(row, 2, QTableWidgetItem(s.get("phone", "")))
            self.table.setItem(row, 3, QTableWidgetItem(str(s.get("last_delivery_date", ""))))
