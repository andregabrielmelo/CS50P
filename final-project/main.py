import sqlalchemy as sa
import sqlalchemy.orm as so
from app import create_app

# Initialize app
app = create_app()

from app import db
from app.models import User     
from create_fake_data import create_fake_expenses, create_fake_categories

@app.shell_context_processor
def make_shell_context():
    create_fake_expenses(20)
    create_fake_categories()
    return {'sa': sa, 'so': so, 'db': db, 'User': User}