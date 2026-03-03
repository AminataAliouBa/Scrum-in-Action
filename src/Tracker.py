"""
Personal Finance Tracker - tracker.py
Logique métier : revenus, dépenses, budgets, économies
"""
from Storage import load_data, save_data


class FinanceTracker:
    def __init__(self):
        self.data = load_data()

    # ─── User Story #1 — Income Tracker ───
    def add_income(self, amount: float, source: str = ""):
        self.data["incomes"].append({"amount": amount, "source": source})
        self.save()

    def get_total_income(self) -> float:
        return sum(i["amount"] for i in self.data["incomes"])

    # ─── User Story #2 — Expense Tracker ───
    def add_expense(self, category: str, amount: float, description: str = ""):
        self.data["expenses"].append({
            "category": category,
            "amount": amount,
            "description": description
        })
        self.save()

    def get_total_expenses(self) -> float:
        return sum(e["amount"] for e in self.data["expenses"])

    def get_all_expenses(self) -> list:
        return self.data["expenses"]

    def get_spent_by_category(self, category: str) -> float:
        return sum(
            e["amount"] for e in self.data["expenses"]
            if e["category"].lower() == category.lower()
        )

    # ─── User Story #3 — Budget Planner ───
    def set_budget(self, category: str, amount: float):
        self.data["budgets"][category] = amount
        self.save()

    def get_budget(self, category: str):
        return self.data["budgets"].get(category)

    def is_over_budget(self, category: str) -> bool:
        budget = self.get_budget(category)
        if budget is None:
            return False
        return self.get_spent_by_category(category) > budget

    # ─── User Story #4 — Savings Tracker ───
    def get_savings(self) -> float:
        return self.get_total_income() - self.get_total_expenses()

    # ─── User Story #5 — Financial Summary ───
    def print_summary(self):
        income = self.get_total_income()
        expenses = self.get_total_expenses()
        savings = self.get_savings()

        print("\n" + "=" * 45)
        print("       📊 RÉSUMÉ FINANCIER DU MOIS")
        print("=" * 45)

        print("\nREVENUS")
        for inc in self.data["incomes"]:
            src = f"({inc['source']})" if inc["source"] else ""
            print(f"  + {inc['amount']:>9.2f}€  {src}")
        print(f"  {'TOTAL':>12}: {income:.2f}€")

        print("\nDÉPENSES PAR CATÉGORIE")
        categories = {}
        for exp in self.data["expenses"]:
            cat = exp["category"]
            categories[cat] = categories.get(cat, 0) + exp["amount"]

        for cat, total in sorted(categories.items()):
            budget = self.get_budget(cat)
            budget_str = f"/ budget {budget:.2f}€" if budget else ""
            over = " ⚠️ DÉPASSÉ" if budget and total > budget else ""
            print(f"  {cat:<15} {total:>8.2f}€  {budget_str}{over}")
        print(f"  {'TOTAL':>12}: {expenses:.2f}€")

        print("\n" + "-" * 45)
        emoji = "🟢" if savings >= 0 else "🔴"
        label = "ÉCONOMIES" if savings >= 0 else "DÉFICIT"
        print(f"  {label:<20} {savings:>+10.2f}€  {emoji}")
        print("=" * 45 + "\n")

    # ─── User Story #6 — Data Persistence ───
    def save(self):
        save_data(self.data)