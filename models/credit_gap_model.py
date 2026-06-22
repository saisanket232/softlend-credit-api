from models.customer_model import db

class CreditGap(db.Model):
    __tablename__ = "credit_gaps"

    id = db.Column(db.Integer, primary_key=True)

    customer_id = db.Column(
        db.Integer,
        db.ForeignKey('customers.id'),
        nullable=False
    )

    factor = db.Column(db.String(100), nullable=False)

    current_value = db.Column(db.String(100), nullable=False)

    ideal_value = db.Column(db.String(100), nullable=False)

    impact = db.Column(db.String(20), nullable=False)

    estimated_score_gain = db.Column(db.Integer, nullable=False)

    action_description = db.Column(db.Text, nullable=False)

    status = db.Column(db.String(20), default="open")

    resolved_at = db.Column(db.DateTime)

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )