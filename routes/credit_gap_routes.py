from flask import Blueprint, request, jsonify
from datetime import datetime

from models.customer_model import Customer, db
from models.credit_gap_model import CreditGap

credit_gap_bp = Blueprint(
    "credit_gap_bp",
    __name__
)
@credit_gap_bp.route(
    "/customers/<int:id>/credit-gaps",
    methods=["POST"]
)
def add_credit_gap(id):

    customer = Customer.query.get(id)

    if not customer:
        return jsonify({
            "error": "Customer not found",
            "code": "CUSTOMER_NOT_FOUND"
        }), 404

    data = request.get_json()

    gap = CreditGap(
        customer_id=id,
        factor=data.get("factor"),
        current_value=data.get("current_value"),
        ideal_value=data.get("ideal_value"),
        impact=data.get("impact"),
        estimated_score_gain=data.get(
            "estimated_score_gain"
        ),
        action_description=data.get(
            "action_description"
        )
    )

    db.session.add(gap)
    db.session.commit()

    return jsonify({
        "id": gap.id,
        "factor": gap.factor,
        "status": gap.status
    }), 201
@credit_gap_bp.route(
    "/credit-gaps/<int:id>/resolve",
    methods=["PATCH"]
)
def resolve_credit_gap(id):

    gap = CreditGap.query.get(id)

    if not gap:
        return jsonify({
            "error": "Gap not found",
            "code": "GAP_NOT_FOUND"
        }), 404

    gap.status = "resolved"
    gap.resolved_at = datetime.now()

    db.session.commit()

    return jsonify({
        "id": gap.id,
        "factor": gap.factor,
        "status": gap.status,
        "resolved_at": gap.resolved_at
    }), 200