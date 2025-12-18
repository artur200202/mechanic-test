from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from models.customer_model import Customer
from models.mechanic_model import Mechanic
from auth import encode_token
from models import db

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    
    customer = Customer.query.filter_by(email=email).first()
    if customer and check_password_hash(customer.password_hash, password):
        token = encode_token(customer.id)
        return jsonify({
            "token": token,
            "message": "Customer login successful",
            "user_type": "customer",
            "user_id": customer.id
        }), 200

    
    mechanic = Mechanic.query.filter_by(email=email).first()
    if mechanic and check_password_hash(mechanic.password_hash, password):
        token = encode_token(mechanic.id)
        return jsonify({
            "token": token,
            "message": "Mechanic login successful",
            "user_type": "mechanic",
            "user_id": mechanic.id
        }), 200

    return jsonify({"message": "Invalid credentials or user not found"}), 401

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    name = data.get("name")
    phone = data.get("phone")
    email = data.get("email")
    password = data.get("password")
    

    
    if not all([name, phone, email, password]):
        return jsonify({"message": "All fields are required"}), 400

    if Customer.query.filter_by(email=email).first():
        return jsonify({"message": "Email already exists"}), 409

    hashed_pw = generate_password_hash(password)

    new_customer = Customer(
        name=name,
        phone=phone,
        email=email,
        password_hash=hashed_pw
    )
    
    db.session.add(new_customer)
    db.session.commit()
    
    token = encode_token(new_customer.id)
    
    return jsonify({
        "message": "Registration successful",
        "user": new_customer.to_dict(),
        "token": token
    }), 201