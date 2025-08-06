from project import show_expenses, analyse_expenses, top_expenses
from tabulate import tabulate

def main():
    test_show_expenses()
    test_analyse_expenses()
    test_top_expenses()

def test_show_expenses():
    expenses = [
        ("2020-01-01", "Food", 100,"Burger"),
        ("2020-01-02", "Food", 200, "Pizza"),
        ("2020-01-03", "Food", 300, "Sushi")
    ]

    assert show_expenses(expenses) == tabulate(expenses, headers=["Date", "Category", "Amount","Description"])

def test_analyse_expenses():
    expenses = [
        ("2020-01-01", "Food", 100,"Burger"),
        ("2020-01-02", "Food", 200, "Pizza"),
        ("2020-01-03", "Food", 300, "Sushi")
    ]

    data = analyse_expenses(expenses)

    # Expected tabulate
    expenses_per_category = {}
    for expense in expenses:
        category = expense[1]
        amount = expense[2]
        if category in expenses_per_category:
            expenses_per_category[category] += amount
        else:
            expenses_per_category[category] = amount
    
    # Prepare data for tabulate
    expected_expenses_per_category = [[category, total] for category, total in expenses_per_category.items()]
    expected_expenses_per_category_table = tabulate(expected_expenses_per_category, headers=["Category", "Total"])

    # Perform assertions
    assert data["total_expenses"] == 600
    assert data["expenses_quantity"] == 3
    assert data["expenses_per_category"].strip() == expected_expenses_per_category_table.strip() # Normalize whitespace for comparison

def test_top_expenses():
    expenses = [
        ("2020-01-01", "Food", 100,"Burger"),
        ("2020-01-02", "Food", 200, "Pizza"),
        ("2020-01-03", "Food", 300, "Sushi")
    ]

    assert top_expenses(expenses) != tabulate(expenses, headers=["Date", "Category", "Amount","Description"])

if __name__ == "__main__":
    main()