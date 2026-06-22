import math
from flask import Blueprint, request, jsonify

from models.customer_model import Customer, db
from models.offer_model import Offer


offer_bp = Blueprint("offer_bp", __name__)
@offer_bp.route("/customers/<int:id>/offers", methods=["POST"])
def create_offer(id):

    customer = Customer.query.get(id)

    if not customer:
        return jsonify({
            "error":"Customer not found",
            "code":"CUSTOMER_NOT_FOUND"
        }),404


    data = request.get_json()


    offer = Offer(

        customer_id=id,

        lender=data["lender"],

        amount=data["amount"],

        interest_rate=data["interest_rate"],

        tenure_months=data["tenure_months"],

        min_score_required=data["min_score_required"],

        status="pending"
    )

    db.session.add(offer)

    db.session.commit()


    return jsonify({

        "id":offer.id,

        "lender":offer.lender,

        "status":offer.status

    }),201
@offer_bp.route("/customers/<int:id>/offers", methods=["GET"])
def get_offers(id):

    customer = Customer.query.get(id)

    if not customer:
        return jsonify({
            "error": "Customer not found",
            "code": "CUSTOMER_NOT_FOUND"
        }), 404


    offers = Offer.query.filter_by(customer_id=id).all()

    response = []

    current_score = customer.cibil_score or 0


    for offer in offers:

        locked = current_score < offer.min_score_required

        score_gap = max(
            0,
            offer.min_score_required - current_score
        )

        response.append({

            "id": offer.id,
            "lender": offer.lender,
            "amount": offer.amount,
            "interest_rate": offer.interest_rate,
            "tenure_months": offer.tenure_months,
            "min_score_required": offer.min_score_required,
            "status": offer.status,
            "locked": locked,
            "score_gap": score_gap

        })

    return jsonify(response), 200

@offer_bp.route("/offers/<int:id>/status", methods=["PATCH"])
def update_offer_status(id):

    offer = Offer.query.get(id)

    if not offer:
        return jsonify({
            "error": "Offer not found",
            "code": "OFFER_NOT_FOUND"
        }), 404


    customer = Customer.query.get(offer.customer_id)

    data = request.get_json()

    new_status = data.get("status")

    if new_status not in {"active", "disbursed"}:
        return jsonify({
            "error": "Invalid transition",
            "code": "INVALID_TRANSITION"
        }), 422


    valid_transitions = {

        "pending": "active",

        "active": "disbursed"

    }


    if offer.status not in valid_transitions:

        return jsonify({
            "error": "Invalid transition",
            "code": "INVALID_TRANSITION"
        }), 422


    if valid_transitions[offer.status] != new_status:

        return jsonify({
            "error": "Invalid transition",
            "code": "INVALID_TRANSITION"
        }), 422


    # score-gating logic
    if new_status == "active":

        if customer.cibil_score < offer.min_score_required:

            return jsonify({

                "error":
                f"Offer is locked. Customer score {customer.cibil_score} is below required {offer.min_score_required}.",

                "code": "OFFER_LOCKED"

            }), 422


    offer.status = new_status

    db.session.commit()


    return jsonify({

        "id": offer.id,

        "status": offer.status

    }), 200
@offer_bp.route("/offers/<int:id>/emi", methods=["GET"])
def calculate_emi(id):

    offer = Offer.query.get(id)

    if not offer:

        return jsonify({

            "error": "Offer not found",

            "code": "OFFER_NOT_FOUND"

        }), 404


    P = offer.amount

    r = offer.interest_rate / 12 / 100

    n = offer.tenure_months


    emi = (

        P * r * (1 + r) ** n

    ) / (

        ((1 + r) ** n) - 1

    )


    return jsonify({

        "offer_id": offer.id,

        "principal": P,

        "interest_rate": offer.interest_rate,

        "tenure_months": n,

        "monthly_emi": round(emi, 2)

    }), 200