from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "mart_db")

COLORS = {
    "deep": "#080808",
    "primary": "#0d0d0d",
    "panel": "#111111",
    "card": "#161616",
    "surface": "#1c1c1c",
    "elevated": "#222222",
    "border": "#2a2a2a",
    "muted": "#333333",
    "teal": "#00d4aa",
    "amber": "#f5a623",
    "danger": "#e03e3e",
    "success": "#2ecc71",
    "text_primary": "#e8e8e8",
    "text_secondary": "#888888",
    "text_muted": "#555555",
}

GST_RATE = 0.17
