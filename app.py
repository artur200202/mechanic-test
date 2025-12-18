from flask import Flask
from flask_cors import CORS
from models import db
from config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    CORS(app)

    app.config.from_object(config_class)
    db.init_app(app)


    from routes.customer_routes import customer_bp
    from routes.mechanic_routes import mechanic_bp
    from routes.service_ticket_routes import ticket_bp
    from routes.auth_routes import auth_bp

    app.register_blueprint(customer_bp)
    app.register_blueprint(mechanic_bp)
    app.register_blueprint(ticket_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')    

    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == "__main__":
    app.run()
