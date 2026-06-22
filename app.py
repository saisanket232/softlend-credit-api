from flask import Flask
from config import Config
from models.customer_model import db
from routes.customer_routes import customer_bp
from routes.credit_gap_routes import credit_gap_bp
from routes.offer_routes import offer_bp

app = Flask(__name__)

# Load configuration
app.config.from_object(Config)
#print(app.config["SQLALCHEMY_DATABASE_URI"])

# Initialize database
db.init_app(app)

# Register blueprint
app.register_blueprint(customer_bp)
app.register_blueprint(credit_gap_bp)
app.register_blueprint(offer_bp)
# Create tables
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return "Softlend Backend API Running"

if __name__ == "__main__":
    app.run(debug=True)