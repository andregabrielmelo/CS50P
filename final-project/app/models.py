from datetime import datetime, timezone, timedelta
from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import login
from hashlib import md5
from flask import url_for
import secrets

from flask_login import current_user

class Category(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(64), index=True, unique=True, 
                            default=['Food', 'Transport', 'Entertainment', 'Health', 'Gym', 'Education', 'Clothing', 'Utilities', 'Rent', 'Other'])

    def __repr__(self):
        return f'<Category {self.name}>'

# Understand api
class PaginatedAPIMixin(object):
    @staticmethod
    def to_collection_dict(query, page, per_page, endpoint, **kwargs):
        resources = db.paginate(query, page=page, per_page=per_page,
                                error_out=False)
        data = {
            'items': [item.to_dict() for item in resources.items],
            '_meta': {
                'page': page,
                'per_page': per_page,
                'total_pages': resources.pages,
                'total_items': resources.total
            },
            '_links': {
                'self': url_for(endpoint, page=page, per_page=per_page,
                                **kwargs),
                'next': url_for(endpoint, page=page + 1, per_page=per_page,
                                **kwargs) if resources.has_next else None,
                'prev': url_for(endpoint, page=page - 1, per_page=per_page,
                                **kwargs) if resources.has_prev else None
            }
        }
        return data

class User(UserMixin, db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True,
                                                unique=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), index=True,
                                             unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))
    about_me: so.Mapped[Optional[str]] = so.mapped_column(sa.String(140))
    last_seen: so.Mapped[Optional[datetime]] = so.mapped_column(
        default=lambda: datetime.now(timezone.utc))
    token: so.Mapped[Optional[str]] = so.mapped_column(
        sa.String(32), index=True, unique=True)
    token_expiration: so.Mapped[Optional[datetime]]

    def __repr__(self):
        return '<User {}>'.format(self.username)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def get_token(self, expires_in=3600):
        now = datetime.now(timezone.utc)
        if self.token and self.token_expiration.replace(
                tzinfo=timezone.utc) > now + timedelta(seconds=60):
            return self.token
        self.token = secrets.token_hex(16)
        self.token_expiration = now + timedelta(seconds=expires_in)
        db.session.add(self)
        return self.token

    def revoke_token(self):
        self.token_expiration = datetime.now(timezone.utc) - timedelta(
            seconds=1)

    @staticmethod
    def check_token(token):
        user = db.session.scalar(sa.select(User).where(User.token == token))
        if user is None or user.token_expiration.replace(
                tzinfo=timezone.utc) < datetime.now(timezone.utc):
            return None
        return user

    # def avatar(self, size):
    #     digest = md5(self.email.lower().encode('utf-8')).hexdigest()
    #     return f'https://www.gravatar.com/avatar/{digest}?d=identicon&s={size}' 

# Make it
class Expense(PaginatedAPIMixin, db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    date: so.Mapped[Optional[datetime]] = so.mapped_column(sa.Date, index=True)
    amount: so.Mapped[float] = so.mapped_column(sa.Float)
    category: so.Mapped[Optional[str]] = so.mapped_column(sa.String(64))
    description: so.Mapped[Optional[str]] = so.mapped_column(sa.String(140))
    user_id: so.Mapped[int] = so.mapped_column(sa.Integer, sa.ForeignKey('user.id'), default=lambda: current_user.id)

    def __repr__(self):
        return f'<Finances {self.category} {self.amount} {self.date} {self.description}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'category': self.category,
            'amount': self.amount,
            'date': self.date,
            'description': self.description
        }
    
    def from_dict(self, data):
        for field in ['date', 'category', 'amount', 'description']:
            if field in data:
                setattr(self, field, data[field])

    def verify_expense(self, data):
        # Verify ig it has enough data
        for field in ['date', 'category', 'amount', 'description']:
            if field not in data:
                return f"{field.capitalize()} is missing"
            
        # Verify if the data is valid
        try:
            # Transform string to date object
            data['date'] = datetime.strptime(data['date'], "%m-%d-%Y")
        except ValueError:
            return "Date format is invalid"
        
        # Verify if category is valid
        if data['category'] not in [category for category in sa.select(Category.name).all()]:
            return "Category is invalid"
        
        # Verify if amount is valid
        try:
            data['amount'] = float(data['amount'])
        except ValueError:
            return "Amount is invalid"
        
        return None
        
# Login 
@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))
    


