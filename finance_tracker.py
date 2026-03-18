import json
import os

class FinanceTracker:
    def __init__(self, filename='expenses.json'):
        self.filename = filename
        self.expenses = self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.expenses, f, indent=4)

    def add_expense(self, category, amount, description):
        self.expenses.append({
            "category": category,
            "amount": float(amount),
            "description": description
        })
        self.save_data()
        print("Expense added successfully!")

    def show_report(self):
        totals = {}
        for item in self.expenses:
            cat = item['category']
            totals[cat] = totals.get(cat, 0) + item['amount']
        
        print("\n--- Spending Report ---")
        for cat, total in totals.items():
            print(f"{cat}: ${total:.2f}")

if __name__ == "__main__":
    tracker = FinanceTracker()
    while True:
        print("\n1. Add Expense\n2. Show Report\n3. Exit")
        choice = input("Choice: ")
        if choice == '1':
            cat = input("Category: ")
            amt = input("Amount: ")
            desc = input("Description: ")
            tracker.add_expense(cat, amt, desc)
        elif choice == '2':
            tracker.show_report()
        elif choice == '3':
            break
