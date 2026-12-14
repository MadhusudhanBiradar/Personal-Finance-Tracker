<div align="center">

# 💰 Personal Finance Tracker CLI

**A lightweight, zero-dependency Python command-line application for tracking income, categorizing expenses, and monitoring real-time net balance.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Architecture](https://img.shields.io/badge/Design-Object--Oriented-0284C7?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero-10B981?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)

</div>

---

## 📌 Overview

**Personal Finance Tracker CLI** is an interactive terminal utility built with Object-Oriented Python. It replaces messy spreadsheets for quick daily cash-flow logging—letting you record income streams, categorize expenses, inspect itemized transaction histories, and compute net savings on the fly using pure Python standard structures.

### ✨ Key Features
* **Income Logging:** Record earnings tagged by source (e.g., *Salary, Freelance, Dividends*).
* **Expense Categorization:** Track outgoing cash flow grouped by spending category (e.g., *Rent, Food, Travel, Bills*).
* **Itemized Ledger View:** Separate, cleanly formatted terminal views for all income and expense entries.
* **Real-Time Balance Engine:** Automatically aggregates total inflows, total outflows, and remaining net balance.
* **Zero External Libraries:** Runs out of the box on any system with Python 3 installed—no `pip install` required.

---

## 🏗️ How It Works (Architecture)

The application encapsulates state and financial logic inside a single `FinanceTracker` class driven by an interactive CLI event loop:

```text
┌──────────────────────────────────────────────────────────┐
│                 CLI Menu Loop (while True)               │
│  [1] Add Income  [2] Add Expense  [3] Ledger  [4] Summary│
└────────────────────────────┬─────────────────────────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────┐
│                  FinanceTracker (OOP)                    │
│                                                          │
│  State:                                                  │
│   ├── self.income   ──▶ [{"amount": float, "source": str}]│
│   └── self.expenses ──▶ [{"amount": float, "category": str}]│
│                                                          │
│  Methods:                                                │
│   ├── add_income() / add_expense()                       │
│   ├── total_income() / total_expenses()                  │
│   ├── calculate_balance() ──▶ income - expenses          │
│   └── display_transactions() / display_summary()         │
└──────────────────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.8 or higher** installed on Windows, macOS, or Linux.
* Verify your installation by running:
  ```bash
  python --version
  ```

### 📥 Installation & Download

#### Option 1: Clone via Git (Recommended)
```bash
# 1. Clone the repository
git clone [https://github.com/MadhsuudhanBiradar/personal-finance-tracker.git](https://github.com/MadhsuudhanBiradar/personal-finance-tracker.git)

# 2. Navigate into the project directory
cd personal-finance-tracker

# 3. Run the application
python finance_tracker.py
```

#### Option 2: Direct ZIP Download
1. Click the green **`<> Code`** button at the top of this repository.
2. Select **`Download ZIP`** and extract the folder to your computer.
3. Open a terminal inside the extracted folder and run:
   ```bash
   python finance_tracker.py
   ```

---

## 💻 Usage & Sample Walkthrough

Once started, select an option from the interactive menu by entering `1` through `5`:

```text
===== PERSONAL FINANCE TRACKER =====
1. Add Income
2. Add Expense
3. View Transactions
4. View Summary
5. Exit
Enter your choice: 1
Enter income amount: 45000
Enter income source: Freelance Project
Income added successfully!

===== PERSONAL FINANCE TRACKER =====
1. Add Income
2. Add Expense
3. View Transactions
4. View Summary
5. Exit
Enter your choice: 2
Enter expense amount: 12500
Enter expense category: Rent & Utilities
Expense added successfully!

===== PERSONAL FINANCE TRACKER =====
1. Add Income
2. Add Expense
3. View Transactions
4. View Summary
5. Exit
Enter your choice: 4

----- FINANCE SUMMARY -----
Total Income: 45000.0
Total Expenses: 12500.0
Current Balance: 32500.0
```

---

## 📂 Project Structure

```text
personal-finance-tracker/
├── finance_tracker.py   # Core FinanceTracker class & interactive CLI loop
└── README.md            # Project documentation and setup guide
```

---

## 🔮 Future Roadmap

Planned enhancements to take this from an in-memory CLI tool to a persistent analytics app:
- [ ] **Persistent Storage:** Save and load transactions automatically using JSON, CSV, or SQLite.
- [ ] **Input Guardrails:** Add `try/except` validation to handle non-numeric inputs gracefully without crashing.
- [ ] **Timestamps & Filtering:** Attach `datetime` stamps to each entry and filter spending by category or month.
- [ ] **Visual Analytics:** Export transaction summaries to Pandas / Matplotlib charts or a Flask web dashboard.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/csv-export`).
3. Commit your changes (`git commit -m "Add CSV export support"`).
4. Push to the branch (`git push origin feature/csv-export`) and open a Pull Request.

---

## 👤 Author

**Madhusudhan Biradar**
* GitHub: [@MadhsuudhanBiradar](https://github.com/MadhsuudhanBiradar)
* LinkedIn: [Madhusudhan Biradar](https://www.linkedin.com/in/madhusudhan-biradar-35b9292a6)
* Email: [madhusudhanbiradar662@gmail.com](mailto:madhusudhanbiradar662@gmail.com)
