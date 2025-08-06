from flask import Flask, request, current_app
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
import logging
from logging.handlers import SMTPHandler, RotatingFileHandler
import os

# Init database
db = SQLAlchemy()

# Init migrate framework
migrate = Migrate()

# Init login 
login = LoginManager()
login.login_view = "auth.login"
login.login_message = 'Please log in to access this page.'

# Make the app
def create_app(config_class=Config):
    # Init application
    app = Flask(__name__) # __name__ for single module. For packages, hardcode the name or __name__.split(".")[0], to get the name of the directory (myapplication/app.py)
    app.config.from_object(Config) # Configuration 

    # Link extensions to the app
    db.init_app(app)
    migrate.init_app(app, db)
    login.init_app(app)

    # Blueprints
    # Main blueprint
    from app.main import bp as main_bp
    app.register_blueprint(main_bp)

    # Error handling blueprint
    from app.errors import bp as errors_bp
    app.register_blueprint(errors_bp)

    # Auth blueprint
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth') 

    if not app.debug and not app.testing:
        # ... no changes to logging setup
        # Keep a log

        # Verifiy if there is a log directory, if not, create it
        if not os.path.exists('logs'):
            os.mkdir('logs')

        # Create the log file
        # Max size 10 Kb
        # Keep the last 10 files
        file_handler = RotatingFileHandler('logs/app.log', maxBytes=10240,
                                        backupCount=10)
        
        # Set the format of the log a format that includes the timestamp, 
        # the logging level, the message and the source file and line number 
        # from where the log entry originated.
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'))
        file_handler.setLevel(logging.INFO)

        app.logger.addHandler(file_handler)
        app.logger.setLevel(logging.INFO)
        app.logger.info('App startup')

    return app

# Import things from app
from app import models # Avoid circular imports
