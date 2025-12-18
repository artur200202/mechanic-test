from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from models import db
from models.mechanic_model import Mechanic

mechanic_bp = Blueprint("mechanic_bp", __name__)

@mechanic_bp.route("/mechanics", methods=["GET"])
def get_mechanics():
    mechanics = Mechanic.query.all()
    return jsonify([m.to_dict() for m in mechanics])

@mechanic_bp.route("/mechanics", methods=["POST"])
def create_mechanic():
    data = request.json
    
    if not data.get("password") or not data.get("email"):
         return jsonify({"message": "Email and Password are required"}), 400

    new_mechanic = Mechanic(
        name=data.get("name"),
        phone=data.get("phone"),
        specialization=data.get("specialization"),
        email=data.get("email"),
        password_hash=generate_password_hash(data.get("password"))
    )
    db.session.add(new_mechanic)
    db.session.commit()
    return jsonify(new_mechanic.to_dict()), 201

@mechanic_bp.route("/mechanics/<int:id>", methods=["GET"])
def get_mechanic(id):
    mechanic = Mechanic.query.get_or_404(id)
    return jsonify(mechanic.to_dict())

@mechanic_bp.route("/mechanics/<int:id>", methods=["PUT"])
def update_mechanic(id):
    mechanic = Mechanic.query.get_or_404(id)
    data = request.json

    mechanic.name = data.get("name", mechanic.name)
    mechanic.phone = data.get("phone", mechanic.phone)
    mechanic.specialization = data.get("specialization", mechanic.specialization)
    mechanic.email = data.get("email", mechanic.email)

    db.session.commit()
    return jsonify(mechanic.to_dict())

@mechanic_bp.route("/mechanics/<int:id>", methods=["DELETE"])
def delete_mechanic(id):
    mechanic = Mechanic.query.get_or_404(id)
    db.session.delete(mechanic)
    db.session.commit()
    return jsonify({"message": "Mechanic deleted"})