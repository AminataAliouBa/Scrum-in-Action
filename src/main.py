"""
Personal Finance Tracker - main.py
Point d'entrée de l'application CLI
"""
from Tracker import FinanceTracker


def print_menu():
    print("\n" + "=" * 40)
    print("   💰 PERSONAL FINANCE TRACKER")
    print("=" * 40)
    print("1. Ajouter un revenu")
    print("2. Ajouter une dépense")
    print("3. Définir un budget par catégorie")
    print("4. Voir mes économies")
    print("5. Résumé financier complet")
    print("6. Lister toutes les dépenses")
    print("0. Quitter")
    print("-" * 40)


def main():
    tracker = FinanceTracker()
    print("\n✅ Données chargées depuis data.json")

    while True:
        print_menu()
        choice = input("Votre choix : ").strip()

        if choice == "1":
            try:
                amount = float(input("Montant du revenu (€) : "))
                source = input("Source (ex: Salaire, Freelance) : ").strip()
                tracker.add_income(amount, source)
                print(f"✅ Revenu de {amount:.2f}€ ajouté")
                print(f"   Total revenus : {tracker.get_total_income():.2f}€")
            except ValueError:
                print("❌ Montant invalide.")

        elif choice == "2":
            print("Catégories : Food, Rent, Utilities, Transport, Entertainment, Other")
            try:
                category = input("Catégorie : ").strip().capitalize()
                amount = float(input("Montant (€) : "))
                description = input("Description (optionnel) : ").strip()
                tracker.add_expense(category, amount, description)
                print(f"✅ Dépense de {amount:.2f}€ ajoutée dans '{category}'")
                budget = tracker.get_budget(category)
                if budget:
                    spent = tracker.get_spent_by_category(category)
                    status = "⚠️ DÉPASSÉ !" if spent > budget else "✅ OK"
                    print(f"   Budget '{category}' : {spent:.2f}€ / {budget:.2f}€  {status}")
            except ValueError:
                print("❌ Montant invalide.")

        elif choice == "3":
            category = input("Catégorie : ").strip().capitalize()
            try:
                budget = float(input(f"Budget mensuel pour '{category}' (€) : "))
                tracker.set_budget(category, budget)
                print(f"✅ Budget de {budget:.2f}€ défini pour '{category}'")
            except ValueError:
                print("❌ Montant invalide.")

        elif choice == "4":
            savings = tracker.get_savings()
            income = tracker.get_total_income()
            expenses = tracker.get_total_expenses()
            print(f"\n💰 Revenus    : {income:.2f}€")
            print(f"   Dépenses   : {expenses:.2f}€")
            print(f"   ─────────────")
            emoji = "🟢" if savings >= 0 else "🔴"
            label = "Économies" if savings >= 0 else "Déficit"
            print(f"   {label}  : {savings:+.2f}€  {emoji}")

        elif choice == "5":
            tracker.print_summary()

        elif choice == "6":
            expenses = tracker.get_all_expenses()
            if not expenses:
                print("\n📭 Aucune dépense enregistrée.")
            else:
                print(f"\n{'#':<4} {'Catégorie':<15} {'Montant':>10}  Description")
                print("-" * 50)
                for i, exp in enumerate(expenses, 1):
                    print(f"{i:<4} {exp['category']:<15} {exp['amount']:>9.2f}€  {exp.get('description','')}")

        elif choice == "0":
            tracker.save()
            print("\n✅ Données sauvegardées. À bientôt ! 👋\n")
            break

        else:
            print("❌ Choix invalide.")


if __name__ == "__main__":
    main()
'''

---

**Structure du projet à créer sur GitHub :**


finance-tracker/
├── main.py       ← lancer avec python main.py
├── tracker.py    ← logique métier
├── storage.py    ← lecture/écriture JSON
└── data.json     ← créé automatiquement au premier lancement

'''