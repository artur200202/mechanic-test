from models import db

class ServiceTicket(db.Model):
    __tablename__ = "service_tickets"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=False)
    mechanic_id = db.Column(db.Integer, db.ForeignKey("mechanics.id"), nullable=False)

    vehicle = db.Column(db.String(150), nullable=True)
    issue = db.Column(db.String(250), nullable=False)
    status = db.Column(db.String(50), default="Pending")

    customer = db.relationship("Customer", backref="tickets")
    mechanic = db.relationship("Mechanic", backref="tickets")

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "customer_name": self.customer.name if self.customer else None,
            "mechanic_id": self.mechanic_id,
            "mechanic_name": self.mechanic.name if self.mechanic else None,
            "vehicle": self.vehicle,
            "issue": self.issue,
            "status": self.status,
        }