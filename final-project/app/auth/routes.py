from flask import render_template, flash, redirect, url_for
from app.auth import bp
from app.auth.forms import LoginForm, RegistrationForm
from flask_login import current_user, login_user, logout_user
import sqlalchemy as sa
from app import db
from app.models import User
from flask import request
from urllib.parse import urlsplit

@bp.route('/login', methods=['GET', 'POST'])
def login():

    # If the user is already authenticated, redirect to the index page
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    # If the user is not authenticated, show the login form
    form = LoginForm()

    # If the form is submitted and validated
    if form.validate_on_submit():

        # Get user from the database with that username
        user = db.session.scalar(
            sa.select(User).where(User.username == form.username.data))
        
        # Check if the password of the user match the password in the form
        if user is None or not user.check_password(form.password.data):
            flash("Invalid username or password")
            return redirect(url_for("auth.login"))
        
        # Login user
        login_user(user, remember=form.remember_me.data)

        # Redirect the user to the correct page
        # If the user was trying to access a page that required login, redirect to that page
        # If not, redirect to the index
        next_page = request.args.get("next")
        if not next_page or urlsplit(next_page).netloc != "":
            next_page = url_for("main.index")
        
        # Redirect
        return redirect(next_page)
    
    return render_template('auth/login.html', title='Sign In', form=form)

@bp.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("main.index"))

@bp.route("/register", methods=["GET", "POST"])    
def register():

    # Verifies if the user is already authenticated
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))
    
    # Show the registration form
    form = RegistrationForm()
     
    # If the form is submitted and validated
    if form.validate_on_submit():

        # Create a new user
        user = User(username=form.username.data, email=form.email.data)

        # Set the password of the user
        user.set_password(form.password.data)

        # Add the user to the database
        db.session.add(user)
        db.session.commit()
        flash("Congratulations, you are now a registered user!")
        
        # Redirect to the login page
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html", title="Register" , form=form)
