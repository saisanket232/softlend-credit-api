from models.customer_model import db
from datetime import datetime


class Offer(db.Model):

    __tablename__ = "offers"

    id = db.Column(db.Integer, primary_key=True)

    customer_id = db.Column(
        db.Integer,
        db.ForeignKey("customers.id"),
        nullable=False
    )

    lender = db.Column(db.String(100), nullable=False)

    amount = db.Column(db.Float, nullable=False)

    interest_rate = db.Column(db.Float, nullable=False)

    tenure_months = db.Column(db.Integer, nullable=False)

    min_score_required = db.Column(
        db.Integer,
        default=650
    )

    status = db.Column(
        db.String(20),
        default="pending"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.now
    )