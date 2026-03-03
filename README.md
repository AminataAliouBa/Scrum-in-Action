# 💰 Personal Finance Tracker

A simple CLI app to track your income, expenses, and savings — built with Python as part of a **ScrumBan** exercise.

---

## 🚀 Getting Started

**Requirements:** Python 3.10+, no external dependencies.
```bash
# Clone the repository
git clone https://github.com/<your-username>/finance-tracker.git
cd finance-tracker

# Run the app
python main.py
```

A `data.json` file will be created automatically on first launch.

---

## 📁 Project Structure
```
finance-tracker/
├── main.py       # CLI entry point (menu & user interactions)
├── tracker.py    # Business logic (incomes, expenses, budgets, savings)
├── storage.py    # Data persistence (read/write JSON)
└── data.json     # Auto-generated — your financial data
```

---

## ✨ Features

| # | User Story | Description |
|---|---|---|
| 1 | **Income Tracker** | Add monthly income with a source label |
| 2 | **Expense Tracker** | Log expenses by category (Food, Rent, Utilities…) |
| 3 | **Budget Planner** | Set monthly budgets per category with overspend alerts |
| 4 | **Savings Tracker** | See how much you've saved this month |
| 5 | **Financial Summary** | Full monthly overview: income, expenses by category, balance |
| 6 | **Data Persistence** | Data saved to `data.json` and reloaded on startup |

---

## 🖥️ Usage
```
========================================
   💰 PERSONAL FINANCE TRACKER
========================================
1. Ajouter un revenu
2. Ajouter une dépense
3. Définir un budget par catégorie
4. Voir mes économies
5. Résumé financier complet
6. Lister toutes les dépenses
0. Quitter
----------------------------------------
```

### Example session
```
> 1
Montant du revenu (€) : 2500
Source : Salaire
✅ Revenu de 2500.00€ ajouté — Total : 2500.00€

> 2
Catégorie : Food
Montant (€) : 320
✅ Dépense de 320.00€ ajoutée dans 'Food'

> 5
=============================================
       📊 RÉSUMÉ FINANCIER DU MOIS
=============================================
REVENUS
  +   2500.00€  (Salaire)
        TOTAL: 2500.00€

DÉPENSES PAR CATÉGORIE
  Food              320.00€
        TOTAL: 320.00€

---------------------------------------------
  ÉCONOMIES              +2180.00€  🟢
=============================================
```

---

## 🗂️ Data Format
```json
{
  "incomes": [
    { "amount": 2500.0, "source": "Salaire" }
  ],
  "expenses": [
    { "category": "Food", "amount": 320.0, "description": "Courses du mois" }
  ],
  "budgets": {
    "Food": 400.0,
    "Rent": 900.0
  }
}
```

---

## 👥 Built with ScrumBan

This project was developed during a **ScrumBan** workshop (3 sprints × 60 min) using:

- **GitHub Issues** to track user stories
- **GitHub Projects** (Kanban board) to visualize sprint progress
- **Role rotation** — each team member played PO, Scrum Master, and Developer

| Sprint | Stories delivered |
|---|---|
| Sprint 1 | Income Tracker, Expense Tracker |
| Sprint 2 | Budget Planner, Savings Tracker |
| Sprint 3 | Financial Summary, Data Persistence |

---

## 🤝 Contributing

1. Fork the repo
2. Create a branch: `git checkout -b feat/your-feature`
3. Commit with a reference: `git commit -m "feat: add CSV export - closes #7"`
4. Push and open a Pull Request

---

## 📄 License

MIT — free to use and modify.
