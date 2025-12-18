import unittest
import sys
import os
from werkzeug.security import generate_password_hash

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app
from models import db, Mechanic

class MechanicTestCase(unittest.TestCase):
    
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
        self.client = app.test_client()

        with app.app_context():
            db.create_all()
            self.test_mechanic = Mechanic(
                name="Greg Jef",
                email="tester@gmail.com",
                phone="210-222-2222",
                specialization="Brakes",
                password=generate_password_hash('123')
            )
            db.session.add(self.test_mechanic)
            db.session.commit()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_create_mechanic(self):
        payload = {
            "name": "David Jeff",
            "email": "test@email.com",
            "phone": "220-222-2222",
            "specialization": "Engines",
            "password": "securepassword"
        }
        response = self.client.post('/mechanics', json=payload)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json['email'], 'test@email.com')

    def test_invalid_create(self):
        payload = {
            "email": "test@email.com",
            "password": "123"
        }
        response = self.client.post('/mechanics', json=payload)
        self.assertEqual(response.status_code, 400)

    def test_get_mechanics(self):
        response = self.client.get('/mechanics')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json[0]['email'], 'tester@gmail.com')

    def test_login(self):
        login_creds = {
            "email": "tester@gmail.com",
            "password": "123"
        }
        response = self.client.post('/auth/login', json=login_creds)
        self.assertEqual(response.status_code, 200)
        self.assertIn('token', response.json)

if __name__ == '__main__':
    unittest.main()