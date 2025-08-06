import sqlite3
import tabulate

conn = sqlite3.connect('app.db')
cursor = conn.cursor()

def main():
  
  tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()  

  # Get expenses from the database
  expenses = cursor.execute("SELECT date, category, amount, description FROM expense").fetchall()

  # Show expenses
  print("\nExpenses:")
  print(show_expenses(expenses))

  # Analyse expenses
  print("\nAnalysis:")
  data = analyse_expenses(expenses)
  print(data["expenses_per_category"])
  print(f"Quantity of expenses: {data['expenses_quantity']}")
  print(f"Total expenses: {data['total_expenses']}")

  # Top expenses
  print("\nTop expenses:")
  print(top_expenses(expenses))

  conn.close()

def show_expenses(expenses):

  # Tabulate expenses
  expenses = tabulate.tabulate(expenses, headers=["Date", "Category", "Amount", "Description"])

  # Print expenses
  return expenses

def analyse_expenses(expenses):

  # Get categories
  categories = set(expense[1] for expense in expenses)
  categories = list(categories)

  # Get total expenses
  total_expenses = sum(expense[2] for expense in expenses)

  # Get expenses quantity
  expenses_quantity = len(expenses)

  # Get expenses per category
  expenses_per_category = {}
  for expense in expenses:
    if expense[1] not in expenses_per_category:
      expenses_per_category[(expense[1])] = expense[2]
    else:
      expenses_per_category[(expense[1])] += expense[2]

  # Tabulate expenses per category
  expenses_per_category = tabulate.tabulate([[category, total] for category, total in expenses_per_category.items()],
                                            headers=["Category", "Total"])

  # Get data
  data = {
    "total_expenses": float(total_expenses),
    "expenses_quantity": int(expenses_quantity),
    "expenses_per_category": expenses_per_category
  }

  return data

def top_expenses(expenses, top=5):

  # Get top expenses
  top_expenses = sorted(expenses, key=lambda x: x[2], reverse=True)[:top]

  # Tabulate top expenses
  top_expenses = tabulate.tabulate(top_expenses, headers=["Date", "Amount", "Category", "Description"])

  # Print top expenses
  return top_expenses

if __name__ == "__main__":
  main()