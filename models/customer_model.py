from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Customer(db.Model):
    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    mobile = db.Column(db.String(15), unique=True, nullable=False)
    pan = db.Column(db.String(10), nullable=False)
    cibil_score = db.Column(db.Integer)
    score_fetched_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, server_default=db.func.now())