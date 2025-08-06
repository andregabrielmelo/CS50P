import random
import sys
from faker import Faker
from app import db
from app.models import Expense, Category

def create_fake_expenses(n):
    """Generate fake expenses."""
    categories = ['Food', 'Transport', 'Entertainment', 'Health', 'Gym', 'Education', 'Clothing', 'Utilities', 'Rent', 'Other']

    faker = Faker()
    for i in range(n):
        expense = Expense(category=faker.word(ext_word_list=categories),
                    user_id=3,
                    amount=random.uniform(10, 1000),
                    date=faker.date_this_year(),
                    description=faker.sentence())
        db.session.add(expense)
    db.session.commit()
    print(f'Added {n} fake expenses to the database.')

def create_fake_categories():
    """Generate fake categories."""
    categories = ['Food', 'Transport', 'Entertainment', 'Health', 'Gym', 'Education', 'Clothing', 'Utilities', 'Rent', 'Other']
    for category in categories:
        db.session.add(Category(name=category))
    db.session.commit()
    print('Added fake categories to the database.')


if __name__ == '__main__':
    if len(sys.argv) <= 1:
        print('Pass the number of expenses you want to create as an argument.')
        sys.exit(1)
    create_fake_expenses(int(sys.argv[1]))