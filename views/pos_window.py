from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
                             QMessageBox, QDialog)
from PyQt5.QtCore import Qt, QTimer
from bson.decimal128 import Decimal128
from datetime import datetime
from models.product import ProductModel
from models.transaction import TransactionModel
from models.customer import CustomerModel
from db.connection import get_db
from config import GST_RATE
from views.receipt_window import ReceiptWindow


class POSWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("POS - Mart Management System")
        self.setMinimumSize(1100, 700)

        self.product_model = ProductModel()
        self.txn_model = TransactionModel()
        self.customer_model = CustomerModel()

        self.cart = []
        self.customer = None

        container = QWidget()
        self.setCentralWidget(container)
        main = QHBoxLayout(container)

        # Left panel
        left = QVBoxLayout()
        self.scan_input = QLineEdit()
        self.scan_input.setPlaceholderText("Scan barcode...")
        self.scan_input.returnPressed.connect(self.scan_product)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["Item", "Category", "Qty", "Unit", "Discount %", "Line Total"])

        left.addWidget(self.scan_input)
        left.addWidget(self.table)

        # Right panel
        right = QVBoxLayout()
        self.total_label = QLabel("Grand Total: 0.00")
        self.total_label.setObjectName("GrandTotal")

        self.customer_input = QLineEdit()
        self.customer_input.setPlaceholderText("Customer phone or loyalty card")

        btn_complete = QPushButton("Complete Sale")
        btn_clear = QPushButton("Clear Cart")
        btn_void = QPushButton("Void Item")

        btn_complete.clicked.connect(self.complete_sale)
        btn_clear.clicked.connect(self.clear_cart)
        btn_void.clicked.connect(self.void_last_item)

        right.addWidget(self.total_label)
        right.addWidget(self.customer_input)
        right.addWidget(btn_complete)
        right.addWidget(btn_clear)
        right.addWidget(btn_void)
        right.addStretch()

        main.addLayout(left, 65)
        main.addLayout(right, 35)

        QTimer.singleShot(100, self.scan_input.setFocus)

    def scan_product(self):
        barcode = self.scan_input.text().strip()
        self.scan_input.clear()
        product = self.product_model.find_by_barcode(barcode)
        if not product:
            QMessageBox.critical(self, "Not Found", "Product not found")
            return

        qty = 1
        line_total = float(product["price"].to_decimal()) * qty
        item = {
            "product_id": product["_id"],
            "barcode": product["barcode"],
            "name": product["name"],
            "category": product["category"],
            "quantity": qty,
            "unit_price": product["price"],
            "discount_percent": product.get("discount_percent", 0),
            "line_total": Decimal128(str(line_total)),
        }
        self.cart.append(item)
        self.product_model.decrement_stock(product["_id"], qty)

        get_db().inventory_logs.insert_one({
            "product_id": product["_id"],
            "product_name": product["name"],
            "change_type": "sale",
            "quantity_change": -qty,
            "quantity_after": product.get("stock_quantity", 0) - qty,
            "performed_by": self.user["_id"],
            "note": "POS sale",
            "logged_at": datetime.utcnow(),
        })

        self.refresh_table()

    def refresh_table(self):
        self.table.setRowCount(0)
        total = 0
        for item in self.cart:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(item["name"]))
            self.table.setItem(row, 1, QTableWidgetItem(item["category"]))
            self.table.setItem(row, 2, QTableWidgetItem(str(item["quantity"])))
            self.table.setItem(row, 3, QTableWidgetItem(str(item["unit_price"].to_decimal())))
            self.table.setItem(row, 4, QTableWidgetItem(str(item["discount_percent"])))
            self.table.setItem(row, 5, QTableWidgetItem(str(item["line_total"].to_decimal())))
            total += float(item["line_total"].to_decimal())

        tax = total * GST_RATE
        grand = total + tax
        self.total_label.setText(f"Grand Total: {grand:.2f}")

    def clear_cart(self):
        self.cart = []
        self.refresh_table()

    def void_last_item(self):
        if self.cart:
            self.cart.pop()
        self.refresh_table()

    def complete_sale(self):
        if not self.cart:
            QMessageBox.warning(self, "Empty", "Cart is empty")
            return

        customer_value = self.customer_input.text().strip()
        customer = None
        if customer_value:
            customer = self.customer_model.find_by_phone_or_card(customer_value)
        self.customer = customer

        subtotal = sum(float(i["line_total"].to_decimal()) for i in self.cart)
        tax = subtotal * GST_RATE
        grand_total = subtotal + tax

        txn = {
            "transaction_code": f"TXN-{datetime.utcnow().strftime('%Y%m%d-%H%M%S')}",
            "cashier_id": self.user["_id"],
            "customer_id": customer["_id"] if customer else None,
            "items": self.cart,
            "subtotal": Decimal128(str(subtotal)),
            "tax_amount": Decimal128(str(tax)),
            "discount_total": Decimal128("0"),
            "grand_total": Decimal128(str(grand_total)),
            "payment_method": "Cash",
            "payment_status": "Paid",
            "loyalty_points_earned": int(grand_total // 20),
        }

        txn_id = self.txn_model.create(txn)

        if customer:
            self.customer_model.add_transaction(customer["_id"], txn_id, txn["loyalty_points_earned"])

        ReceiptWindow(txn, customer).exec_()
        self.clear_cart()
