from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
from models.product import ProductModel


class ProductsPanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Name", "Category", "Price", "Stock", "Barcode"])
        layout.addWidget(self.table)
        self.model = ProductModel()
        self.refresh()

    def refresh(self):
        products = self.model.list_all({"is_active": True})
        self.table.setRowCount(0)
        for p in products:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(p.get("name", "")))
            self.table.setItem(row, 1, QTableWidgetItem(p.get("category", "")))
            self.table.setItem(row, 2, QTableWidgetItem(str(p.get("price", ""))))
            self.table.setItem(row, 3, QTableWidgetItem(str(p.get("stock_quantity", ""))))
            self.table.setItem(row, 4, QTableWidgetItem(p.get("barcode", "")))
