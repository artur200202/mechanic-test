from flask import Blueprint, request, jsonify
from models import db
from models.ticket_model import ServiceTicket

ticket_bp = Blueprint("ticket_bp", __name__)

@ticket_bp.route("/tickets", methods=["GET"])
def get_tickets():
    tickets = ServiceTicket.query.all()
    return jsonify([t.to_dict() for t in tickets])

@ticket_bp.route("/tickets", methods=["POST"])
def create_ticket():
    data = request.json
    if not all(k in data for k in ["customer_id", "mechanic_id", "issue"]):
        return jsonify({"message": "Missing required fields"}), 400

    ticket = ServiceTicket(
        customer_id=data["customer_id"],
        mechanic_id=data["mechanic_id"],
        vehicle=data.get("vehicle"),
        issue=data.get("issue"),
        status=data.get("status", "Pending")
    )
    db.session.add(ticket)
    db.session.commit()
    return jsonify(ticket.to_dict()), 201

@ticket_bp.route("/tickets/<int:id>", methods=["GET"])
def get_ticket(id):
    ticket = ServiceTicket.query.get_or_404(id)
    return jsonify(ticket.to_dict())

@ticket_bp.route("/tickets/<int:id>", methods=["PUT"])
def update_ticket(id):
    ticket = ServiceTicket.query.get_or_404(id)
    data = request.json

    ticket.vehicle = data.get("vehicle", ticket.vehicle)
    ticket.issue = data.get("issue", ticket.issue)
    ticket.status = data.get("status", ticket.status)
    
    if "customer_id" in data:
        ticket.customer_id = data["customer_id"]
    if "mechanic_id" in data:
        ticket.mechanic_id = data["mechanic_id"]

    db.session.commit()
    return jsonify(ticket.to_dict())

@ticket_bp.route("/tickets/<int:id>", methods=["DELETE"])
def delete_ticket(id):
    ticket = ServiceTicket.query.get_or_404(id)
    db.session.delete(ticket)
    db.session.commit()
    return jsonify({"message": "Service ticket deleted"})