from flask import render_template, flash, redirect, url_for, request, session
from app.main.forms import ExpenseForm
from flask_login import current_user, login_user, logout_user, login_required
import sqlalchemy as sa
from app import db
from app.models import User, Expense, Category
from urllib.parse import urlsplit
from datetime import datetime, timezone
from app.main import bp

@bp.route("/")
@bp.route("/index")
@login_required
def index():

    # Get user total expenses
    total_expenses = db.session.query(sa.func.sum(Expense.amount)).filter_by(user_id=current_user.id).scalar()
    quantity_expenses = db.session.query(sa.func.count(Expense.amount)).filter_by(user_id=current_user.id).scalar()

    return render_template("main/index.html", title="Home Page", total_expenses=total_expenses, quantity_expenses=quantity_expenses)

@bp.route("/expenses", methods=["POST", "GET"])
@login_required
def expenses():

    # Create form
    form = ExpenseForm()

    # If the form is submitted
    if request.method == "POST":
        
        # If the form is valid
        if form.validate_on_submit():
            # Get data
            data = {
                "date": form.date.data,
                "category": form.category.data,
                "amount": form.amount.data,
                "description": form.description.data
            }

            # Create expense
            expense = Expense()
            expense.from_dict(data)

            # Add expense to the database
            db.session.add(expense)
            db.session.commit()

            flash("Expense added successfully.")
        else:
            flash("Expense not added. Please check the errors.")

            # Save errors in user session
            session["errors"] = form.errors

        # Always redirect to the same page
        return redirect(url_for("main.expenses"))
        # return render_template("main/expenses.html", title="Expenses", form=form)

    # Verify for session
    errors = session.pop("errors", None)

    # Render page
    return render_template("main/expenses.html", title="Expenses", form=form, errors=errors)

@bp.route("/expense", methods=["GET", "PUT", "DELETE"])
@login_required
def expense():
    # Get id
    id = request.json.get("id", None)

    # Get expense
    expense = Expense.query.get_or_404(id)

    # If the request is a GET
    if request.method == "GET":
        return expense.to_dict()

    # If the request is a PUT
    if request.method == "PUT":
        # Get data
        data = {
            "date": request.json.get("date", expense.date),
            "category": request.json.get("category", expense.category),
            "amount": request.json.get("amount", expense.amount),
            "description": request.json.get("description", expense.description)
        }

        # Update expense
        expense.from_dict(data)

        # Add expense to the database
        db.session.commit()

        return expense.to_dict()

    # If the request is a DELETE
    if request.method == "DELETE":
        db.session.delete(expense)
        db.session.commit()

        return {"message": "Expense deleted successfully."}

@bp.route("/expenses/all", methods=["POST"])
@login_required
def all_expenses():  
    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = min(request.args.get('per_page', 10, type=int), 100)

    # Return JSON response
    return Expense.to_collection_dict(Expense.query.filter_by(user_id=current_user.id), page, per_page, 'main.all_expenses')

@bp.route("/analysis", methods=["GET"])
@login_required
def analysis():
    return render_template("main/analysis.html", title="Analysis")

@bp.route("/analysis/categories", methods=["GET"])
@login_required
def categories():
    # SQLAlchemy query to count the number of expenses per category
    # SELECT category, COUNT(*) AS count
    # FROM expenses
    # GROUP BY category;
    return dict(db.session.query(Expense.category, sa.func.count()).group_by(Expense.category).all())

@bp.route("/analysis/search", methods=["GET"])
def search():
    # Get parameters from data
    parameters = request.args.to_dict()

    # Get order_query
    if parameters["order_by"] == "desc":
        order_query = Expense.amount.desc()
    elif parameters["order_by"] == "asc":
        order_query = Expense.amount.asc()
    else:
        order_query = Expense.id

    # Verify quantity
    if "quantity" not in parameters:
        parameters["quantity"] = 5


    # Get expenses
    expenses = db.session.query(Expense.category, Expense.amount).order_by(order_query).limit(parameters["quantity"]).all()

    array = []
    for key, value in expenses:
        array += [f"{key}: {value:.2f}"]

    print(array)

    # Return results as JSON
    return array


@bp.before_request
def before_request():
    
    if current_user.is_authenticated:
        current_user.last_seen = datetime.now(timezone.utc)
        db.session.commit()

@bp.route("/tests")
def tests():
    return render_template("tests.html", title="Tests")