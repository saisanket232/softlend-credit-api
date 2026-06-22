CREATE TABLE customers (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name VARCHAR(100) NOT NULL,
mobile VARCHAR(15) UNIQUE NOT NULL,
pan VARCHAR(10) NOT NULL,
cibil_score INTEGER,
score_fetched_at TIMESTAMP,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE credit_gaps (
id INTEGER PRIMARY KEY AUTOINCREMENT,
customer_id INTEGER NOT NULL,
factor VARCHAR(100) NOT NULL,
current_value VARCHAR(100) NOT NULL,
ideal_value VARCHAR(100) NOT NULL,
impact TEXT CHECK(impact IN ('high','medium','low')),
estimated_score_gain INTEGER NOT NULL,
action_description TEXT NOT NULL,
status TEXT DEFAULT 'open',
resolved_at TIMESTAMP,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
FOREIGN KEY(customer_id) REFERENCES customers(id)
);

CREATE TABLE offers (
id INTEGER PRIMARY KEY AUTOINCREMENT,
customer_id INTEGER NOT NULL,
lender VARCHAR(100) NOT NULL,
amount REAL NOT NULL,
interest_rate REAL NOT NULL,
tenure_months INTEGER NOT NULL,
min_score_required INTEGER DEFAULT 650,
status TEXT DEFAULT 'pending',
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
FOREIGN KEY(customer_id) REFERENCES customers(id)
);
