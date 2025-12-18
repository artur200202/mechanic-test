from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from models import db
from models.customer_model import Customer

customer_bp = Blueprint("customer_bp", __name__)

@customer_bp.route("/customers", methods=["GET"])
def get_customers():
    customers = Customer.query.all()
    return jsonify([c.to_dict() for c in customers])


@customer_bp.route("/customers", methods=["POST"])
def create_customer():
    data = request.json
    
    
    if not data.get("password"):
        return jsonify({"message": "Password is required"}), 400
        
    new_customer = Customer(
        name=data.get("name"),
        phone=data.get("phone"),
        email=data.get("email"),
        password_hash=generate_password_hash(data.get("password"))
    )
    db.session.add(new_customer)
    db.session.commit()
    return jsonify(new_customer.to_dict()), 201

@customer_bp.route("/customers/<int:id>", methods=["GET"])
def get_customer(id):
    customer = Customer.query.get_or_404(id)
    return jsonify(customer.to_dict())

@customer_bp.route("/customers/<int:id>", methods=["PUT"])
def update_customer(id):
    customer = Customer.query.get_or_404(id)
    data = request.json

    customer.name = data.get("name", customer.name)
    customer.phone = data.get("phone", customer.phone)
    customer.email = data.get("email", customer.email)
    

    db.session.commit()
    return jsonify(customer.to_dict())

@customer_bp.route("/customers/<int:id>", methods=["DELETE"])
def delete_customer(id):
    customer = Customer.query.get_or_404(id)
    db.session.delete(customer)
    db.session.commit()
    return jsonify({"message": "Customer deleted"})