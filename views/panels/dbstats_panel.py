from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTextEdit
from db.connection import get_db


class DBStatsPanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        self.text = QTextEdit()
        self.text.setReadOnly(True)
        layout.addWidget(self.text)
        self.refresh()

    def refresh(self):
        db = get_db()
        stats = db.command("collStats", "transactions")
        indexes = db.transactions.index_information()
        explain = db.products.find({"category": "Dairy", "stock_quantity": {"$lt": 10}}).explain("executionStats")

        content = []
        content.append("=== Collection Stats (transactions) ===")
        content.append(str(stats))
        content.append("\n=== Index Info (transactions) ===")
        content.append(str(indexes))
        content.append("\n=== Explain (products) ===")
        content.append(str(explain))
        self.text.setText("\n".join(content))
