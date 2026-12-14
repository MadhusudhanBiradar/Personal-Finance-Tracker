class FinanceTracker:
    def __init__(self):
        self.income = []
        self.expenses = []

    def add_income(self, amount, source):
        self.income.append({
            "amount": amount,
            "source": source
        })
        print("Income added successfully!")

    def add_expense(self, amount, category):
        self.expenses.append({
            "amount": amount,
            "category": category
        })
        print("Expense added successfully!")

    def total_income(self):
        total = 0
        for i in self.income:
            total = total + i["amount"]
        return total

    def total_expenses(self):
        total = 0
        for i in self.expenses:
            total = total + i["amount"]
        return total

    def calculate_balance(self):
        balance = self.total_income() - self.total_expenses()
        return balance

    def display_transactions(self):
        print("\n----- INCOME DETAILS -----")
        for i in self.income:
            print(i["source"], ":", i["amount"])

        print("\n----- EXPENSE DETAILS -----")
        for i in self.expenses:
            print(i["category"], ":", i["amount"])

    def display_summary(self):
        print("\n----- FINANCE SUMMARY -----")
        print("Total Income:", self.total_income())
        print("Total Expenses:", self.total_expenses())
        print("Current Balance:", self.calculate_balance())


finance = FinanceTracker()

while True:
    print("\n===== PERSONAL FINANCE TRACKER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. View Summary")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter income amount: "))
        source = input("Enter income source: ")
        finance.add_income(amount, source)

    elif choice == 2:
        amount = float(input("Enter expense amount: "))
        category = input("Enter expense category: ")
        finance.add_expense(amount, category)

    elif choice == 3:
        finance.display_transactions()

    elif choice == 4:
        finance.display_summary()

    elif choice == 5:
        print("Thank you for using Personal Finance Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
