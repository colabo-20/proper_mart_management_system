from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QStackedWidget
from PyQt5.QtCore import Qt, QPropertyAnimation
from views.panels.products_panel import ProductsPanel
from views.panels.customers_panel import CustomersPanel
from views.panels.employees_panel import EmployeesPanel
from views.panels.suppliers_panel import SuppliersPanel
from views.panels.reports_panel import ReportsPanel
from views.panels.dbstats_panel import DBStatsPanel
from views.pos_window import POSWindow


class AdminWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Admin Dashboard")
        self.setMinimumSize(1200, 700)

        container = QWidget()
        self.setCentralWidget(container)
        layout = QHBoxLayout(container)

        self.sidebar = QWidget()
        self.sidebar.setFixedWidth(220)
        self.sidebar_layout = QVBoxLayout(self.sidebar)

        self.stack = QStackedWidget()
        self.stack.addWidget(ProductsPanel())
        self.stack.addWidget(CustomersPanel())
        self.stack.addWidget(EmployeesPanel())
        self.stack.addWidget(SuppliersPanel())
        self.stack.addWidget(ReportsPanel())
        self.stack.addWidget(DBStatsPanel())

        buttons = [
            ("Products", 0),
            ("Customers", 1),
            ("Employees", 2),
            ("Suppliers", 3),
            ("Reports", 4),
            ("DB Stats", 5),
        ]

        for text, idx in buttons:
            btn = QPushButton(text)
            btn.clicked.connect(lambda _, i=idx: self.stack.setCurrentIndex(i))
            self.sidebar_layout.addWidget(btn)

        pos_btn = QPushButton("Open POS")
        pos_btn.clicked.connect(self.open_pos)
        self.sidebar_layout.addWidget(pos_btn)

        self.sidebar_layout.addStretch()

        layout.addWidget(self.sidebar)
        layout.addWidget(self.stack)

    def open_pos(self):
        self.pos = POSWindow(self.user)
        self.pos.show()
