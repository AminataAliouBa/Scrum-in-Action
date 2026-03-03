"""
Personal Finance Tracker - storage.py
Lecture et écriture des données dans data.json
"""
import json
import os

DATA_FILE = "data.json"

DEFAULT_DATA = {
    "incomes": [],
    "expenses": [],
    "budgets": {}
}


def load_data() -> dict:
    """Charge les données depuis data.json, crée le fichier si inexistant."""
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict):
    """Sauvegarde les données dans data.json."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)