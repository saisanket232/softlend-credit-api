# Customer Credit Profile & Loan Offer Management API

## Overview

This project implements a backend system for Softlend to manage customer credit profiles, credit improvement actions, and score-gated loan offers.

The API stores customer information, tracks credit score improvement opportunities, and unlocks loan offers only when the customer's CIBIL score satisfies the lender's minimum score requirement.

---

## Tech Stack

* Python
* Flask
* SQLAlchemy
* SQLite
* Postman

---

## Project Structure

```
softlend_backend/
│
├── app.py
├── config.py
├── .env
├── requirements.txt
├── README.md
│
├── database/
│     └── softlend.db
│
├── migrations/
│     └── 001_init.sql
│
├── models/
│     ├── customer_model.py
│     ├── credit_gap_model.py
│     └── offer_model.py
│
├── routes/
│     ├── customer_routes.py
│     ├── credit_gap_routes.py
│     └── offer_routes.py
│
└── postman/
      └── Softlend.postman_collection.json
```

---

# Features

* Customer creation
* Mobile number validation
* PAN validation
* Duplicate customer prevention
* Credit score update
* Credit gap management
* Credit gap resolution
* Credit profile summary
* Offer creation
* Score-gated offer access
* Offer status transition
* EMI calculation
* Improvement summary API
* JSON-based error handling

---

# Database Tables

### customers

Stores customer information and credit score.

### credit_gaps

Stores factors affecting the customer's credit score and recommended actions.

### offers

Stores loan offers with score-based eligibility.

---

# Installation

Clone repository:

```bash
git clone <repository-url>
```

Move into project directory:

```bash
cd softlend_backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the schema migration:

```bash
python scripts/run_migration.py
```

---

# Running the Application

Start Flask server:

```bash
python app.py
```

Server runs on:

```
http://127.0.0.1:5000
```

---

# Postman Usage

Import `postman/Softlend.postman_collection.json` into Postman.
Set the `baseUrl` variable to `http://127.0.0.1:5000` before sending requests.
The collection includes success and failure examples for each endpoint.

---

# API Endpoints

## Customer APIs

### Create Customer

```
POST /customers
```

Request

```json
{
  "name": "Ravi Kumar",
  "mobile": "9876543210",
  "pan": "ABCDE1234F"
}
```

---

### Update Credit Score

```
POST /customers/<id>/credit-score
```

Request

```json
{
  "cibil_score": 750
}
```

---

### Get Credit Profile

```
GET /customers/<id>/credit-profile
```

Returns:

* Customer details
* Credit score
* Open gaps
* Resolved gaps
* Potential score

---

## Credit Gap APIs

### Add Credit Gap

```
POST /customers/<id>/credit-gaps
```

Request

```json
{
  "factor": "Credit utilisation",
  "current_value": "87%",
  "ideal_value": "below 30%",
  "impact": "high",
  "estimated_score_gain": 35,
  "action_description": "Pay down HDFC credit card"
}
```

---

### Resolve Credit Gap

```
PATCH /credit-gaps/<id>/resolve
```

---

## Offer APIs

### Create Offer

```
POST /customers/<id>/offers
```

Request

```json
{
  "lender": "HDFC Bank",
  "amount": 500000,
  "interest_rate": 10.5,
  "tenure_months": 36,
  "min_score_required": 700
}
```

---

### List Offers

```
GET /customers/<id>/offers
```

Returns:

* locked status
* score gap
* offer information

---

### Update Offer Status

```
PATCH /offers/<id>/status
```

Valid transitions:

```
pending → active → disbursed
```

Invalid transitions return:

```
422 UNPROCESSABLE ENTITY
```

---

### Calculate EMI

```
GET /offers/<id>/emi
```

Response example:

```json
{
  "offer_id": 1,
  "principal": 500000,
  "interest_rate": 10.5,
  "tenure_months": 36,
  "monthly_emi": 16251.22
}
```

---

## Bonus API

### Improvement Summary

```
GET /customers/<id>/improvement-summary
```

Returns:

* Resolved gaps
* Score recovered
* Remaining potential gain

---

# Score-Gating Logic

An offer remains locked if:

```
customer.cibil_score < offer.min_score_required
```

Example:

Customer score:

```
620
```

Minimum score required:

```
700
```

Result:

```json
{
  "locked": true,
  "score_gap": 80
}
```

---

# Error Format

All errors follow a consistent JSON format:

```json
{
  "error": "Customer not found",
  "code": "CUSTOMER_NOT_FOUND"
}
```

Examples:

* CUSTOMER_NOT_FOUND
* OFFER_NOT_FOUND
* INVALID_TRANSITION
* OFFER_LOCKED

---

# Postman Collection

The repository includes:

```
postman/Softlend.postman_collection.json
```

The collection contains:

1. Create customer
2. Duplicate mobile validation
3. Update credit score
4. Customer not found
5. Add credit gap
6. Resolve gap
7. Invalid gap ID
8. Get credit profile
9. Create offer
10. List offers
11. Locked offer
12. Activate offer
13. Disburse offer
14. EMI calculation
15. Improvement summary

---

# Future Improvements

* JWT Authentication
* PostgreSQL support
* Swagger documentation
* Request logging middleware
* Docker support
* Email notifications
* External CIBIL integration

---

# Author

Sai Sanket M

Python Backend Developer

2026
