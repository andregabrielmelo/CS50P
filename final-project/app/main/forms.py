from flask_wtf import FlaskForm
from flask_wtf.form import _Auto
from wtforms import StringField, SubmitField, FloatField, SelectField, DateField
from wtforms.validators import ValidationError, DataRequired, Optional
import sqlalchemy as sa
from app import db
from app.models import User, Category
        
class ExpenseForm(FlaskForm):
    amount = FloatField("Amount", validators=[DataRequired()])
    category = SelectField("Category", choices=[], validators=[DataRequired()])
    date = DateField("Date", validators=[DataRequired()])
    description = StringField("Description", validators=[Optional()])
    submit = SubmitField("Add")

    # Define how the form will be created
    def __init__(self, *args, **kwargs):
        # Call the parent constructor
        super(ExpenseForm, self).__init__(*args, **kwargs)

        # Populate the categories choices dinamically
        self.category.choices = [("", "Select category")] + [(category.name, category.name) for category in db.session.query(Category.name).all()]

    def validate_amount(self, field):
        if field.data <= 0.0:
            raise ValidationError("Please insert a positive amount.")
        
    def validate_category(self, field):
        print([name[0] for name in db.session.query(Category.name).all()])
        if field.data not in [name[0] for name in db.session.query(Category.name).all()]:    
            raise ValidationError("Please select a category.")
        
class EmptyForm(FlaskForm):
    submit = SubmitField('Submit')