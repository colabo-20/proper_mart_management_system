from PyQt5.QtWidgets import QApplication
from config import COLORS


def apply_theme(app: QApplication):
    qss = f"""
    QWidget {{
        background: {COLORS['primary']};
        color: {COLORS['text_primary']};
        font-family: 'Segoe UI';
        font-size: 14px;
    }}
    QLineEdit, QTextEdit, QTableWidget {{
        background: {COLORS['surface']};
        border: 1px solid {COLORS['border']};
        padding: 6px;
        border-radius: 6px;
    }}
    QPushButton {{
        background: {COLORS['teal']};
        color: #000;
        padding: 8px 12px;
        border-radius: 8px;
    }}
    QPushButton:hover {{
        background: {COLORS['amber']};
    }}
    QLabel#Title {{
        font-family: 'JetBrains Mono';
        font-size: 32px;
    }}
    QLabel#GrandTotal {{
        font-size: 22px;
        color: {COLORS['teal']};
    }}
    QTableWidget::item:selected {{
        background: {COLORS['elevated']};
    }}
    """
    app.setStyleSheet(qss)
