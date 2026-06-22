from flask import Blueprint, request, jsonify
from models.customer_model import Customer, db
from models.credit_gap_model import CreditGap
from datetime import datetime
import re
customer_bp = Blueprint("customer_bp", __name__)
@customer_bp.route("/customers", methods=["POST"])
def create_customer():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body is required",
            "code": "INVALID_REQUEST"
        }), 400

    name = data.get("name")
    mobile = data.get("mobile")
    pan = data.get("pan")

    if not name or not mobile or not pan:
        return jsonify({
            "error": "name, mobile and pan are required",
            "code": "MISSING_REQUIRED_FIELDS"
        }), 400

    # Mobile validation
    if not re.match(r'^\d{10}$', mobile):
        return jsonify({
            "error": "Mobile must be exactly 10 digits",
            "code": "INVALID_MOBILE"
        }), 400

    # PAN validation
    if not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$', pan):
        return jsonify({
            "error": "Invalid PAN format",
            "code": "INVALID_PAN"
        }), 400

    # Duplicate mobile check
    existing_customer = Customer.query.filter_by(
        mobile=mobile
    ).first()

    if existing_customer:
        return jsonify({
            "error": "Mobile already exists",
            "code": "MOBILE_EXISTS"
        }), 409

    customer = Customer(
        name=name,
        mobile=mobile,
        pan=pan
    )

    db.session.add(customer)
    db.session.commit()

    return jsonify({
        "id": customer.id,
        "name": customer.name,
        "mobile": customer.mobile
    }), 201
@customer_bp.route("/customers/<int:id>/credit-score", methods=["POST"])
def update_credit_score(id):

    customer = Customer.query.get(id)

    if not customer:
        return jsonify({
            "error": "Customer not found",
            "code": "CUSTOMER_NOT_FOUND"
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body is required",
            "code": "INVALID_REQUEST"
        }), 400

    score = data.get("cibil_score")

    if score is None:
        return jsonify({
            "error": "cibil_score is required",
            "code": "MISSING_CIBIL_SCORE"
        }), 400

    customer.cibil_score = score
    customer.score_fetched_at = datetime.now()

    db.session.commit()

    return jsonify({
        "customer_id": customer.id,
        "cibil_score": customer.cibil_score,
        "score_fetched_at":
        customer.score_fetched_at.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }), 200

@customer_bp.route("/customers/<int:id>/credit-profile", methods=["GET"])
def get_credit_profile(id):

    customer = Customer.query.get(id)

    if not customer:
        return jsonify({
            "error": "Customer not found",
            "code": "CUSTOMER_NOT_FOUND"
        }), 404


    gaps = CreditGap.query.filter_by(customer_id=id).all()

    open_gaps = 0
    resolved_gaps = 0
    total_gain = 0

    gap_list = []

    for gap in gaps:

        if gap.status == "open":
            open_gaps += 1
            total_gain += gap.estimated_score_gain

        else:
            resolved_gaps += 1


        gap_list.append({
            "id": gap.id,
            "factor": gap.factor,
            "impact": gap.impact,
            "estimated_score_gain": gap.estimated_score_gain,
            "action_description": gap.action_description,
            "status": gap.status
        })


    current_score = customer.cibil_score or 0

    potential_score = current_score + total_gain


    return jsonify({

        "customer_id": customer.id,
        "name": customer.name,
        "cibil_score": customer.cibil_score,
        "score_fetched_at": customer.score_fetched_at,

        "potential_score": potential_score,

        "gaps": gap_list,

        "open_gaps": open_gaps,

        "resolved_gaps": resolved_gaps

    }), 200
@customer_bp.route("/customers/<int:id>/improvement-summary", methods=["GET"])
def improvement_summary(id):

    customer = Customer.query.get(id)

    if not customer:

        return jsonify({

            "error": "Customer not found",

            "code": "CUSTOMER_NOT_FOUND"

        }), 404


    gaps = CreditGap.query.filter_by(customer_id=id).all()

    resolved_count = 0

    score_recovered = 0

    remaining_gain = 0


    for gap in gaps:

        if gap.status == "resolved":

            resolved_count += 1

            score_recovered += gap.estimated_score_gain

        else:

            remaining_gain += gap.estimated_score_gain


    return jsonify({

        "customer_id": customer.id,

        "resolved_gaps": resolved_count,

        "score_recovered": score_recovered,

        "remaining_potential_gain": remaining_gain

    }), 200