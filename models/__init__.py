from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .customer_model import Customer
from .mechanic_model import Mechanic
from .ticket_model import ServiceTicket