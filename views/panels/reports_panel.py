from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from datetime import datetime, timedelta
from models.transaction import TransactionModel


class ReportsPanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(QLabel("Daily Sales (Last 30 Days)"))
        layout.addWidget(self.canvas)

        self.model = TransactionModel()
        self.render()

    def render(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        from_date = datetime.utcnow() - timedelta(days=30)
        data = self.model.daily_revenue_last_30_days(from_date)
        labels = [d["_id"] for d in data]
        values = [float(d["total_revenue"].to_decimal()) for d in data]
        ax.bar(labels, values, color="#00d4aa")
        ax.tick_params(axis='x', rotation=45)
        self.canvas.draw()
