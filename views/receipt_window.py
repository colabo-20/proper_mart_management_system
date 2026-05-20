from PyQt5.QtWidgets import QDialog, QVBoxLayout, QTextEdit, QPushButton
from datetime import datetime
import os


class ReceiptWindow(QDialog):
    def __init__(self, txn, customer):
        super().__init__()
        self.setWindowTitle("Receipt")
        self.setMinimumSize(520, 600)

        layout = QVBoxLayout(self)
        self.text = QTextEdit()
        self.text.setReadOnly(True)

        receipt = self.build_receipt(txn, customer)
        self.text.setText(receipt)

        btn_close = QPushButton("Close")
        btn_close.clicked.connect(self.close)

        layout.addWidget(self.text)
        layout.addWidget(btn_close)

        self.save_receipt(receipt, txn["transaction_code"])

    def build_receipt(self, txn, customer):
        lines = []
        lines.append("STAR MART — BLUE AREA")
        lines.append("Islamabad Branch")
        lines.append("Tel: +92-51-1234567")
        lines.append("" )
        lines.append(f"Date: {datetime.utcnow().strftime('%Y-%m-%d')}  Time: {datetime.utcnow().strftime('%H:%M')}")
        lines.append(f"Cashier: {txn['cashier_id']}")
        lines.append(f"TXN ID: {txn['_id']}")
        lines.append("" )
        lines.append("ITEM              QTY   TOTAL")
        for item in txn["items"]:
            lines.append(f"{item['name'][:16]:<16} x{item['quantity']}   {item['line_total'].to_decimal()}")
        lines.append("" )
        lines.append(f"Subtotal: {txn['subtotal'].to_decimal()}")
        lines.append(f"GST (17%): {txn['tax_amount'].to_decimal()}")
        lines.append(f"Discount: -{txn['discount_total'].to_decimal()}")
        lines.append(f"GRAND TOTAL: {txn['grand_total'].to_decimal()}")
        lines.append("" )
        lines.append(f"Payment: {txn['payment_method']}")
        if customer:
            lines.append(f"Customer: {customer['name']} ({customer['loyalty_tier']})")
            lines.append(f"Points Earned: +{txn['loyalty_points_earned']}")
            lines.append(f"Total Points: {customer.get('loyalty_points', 0)}")
        lines.append("" )
        lines.append("Thank you for shopping!")
        return "\n".join(lines)

    def save_receipt(self, receipt, code):
        os.makedirs("receipts", exist_ok=True)
        filename = f"receipts/{code}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(receipt)
