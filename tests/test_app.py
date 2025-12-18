from app import create_app
from app.models import Customers, db
import unittest
from werkzeug.security import check_password_hash, generate_password_hash
from app.utils import encode_token

class CustomerTestCase(unittest.TestCase):
    
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
        
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
            
            self.customer = Customers(
                email='tester@gmail.com', 
                firstName='greg', 
                lastName='jef', 
                phone='210-222-2222', 
                address='123 fun st', 
                password=generate_password_hash('123')
            )
            db.session.add(self.customer)
            db.session.commit()
            
            self.token = encode_token(1, 'customer')
    
    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_create_customer(self):
        customer_payload = {
            "firstName": "david",
            "lastName": 'jeff',
            "email": "test@email.com",
            "phone": "220-222-2222",
            "address": "123 fun st.",
            "password": '12334'
        }
        response = self.client.post('/customers', json=customer_payload)
        self.assertEqual(response.status_code, 201)
        
        data = response.get_json()
        self.assertEqual(data['email'], 'test@email.com')
        self.assertTrue(check_password_hash(data['password'], '12334'))
    
    def test_invalid_create(self):
        customer_payload = {
            "lastName": 'jeff',
            "email": "test@email.com",
            "phone": "220-222-2222",
            "address": "123 fun st.",
            "password": '12334'
        }
        response = self.client.post('/customers', json=customer_payload)
        self.assertEqual(response.status_code, 400)
        
        data = response.get_json()
        self.assertIn('firstName', data)
    
    def test_get_customers(self):
        response = self.client.get('/customers')
        self.assertEqual(response.status_code, 200)
        
        data = response.get_json()
        self.assertEqual(data[0]['email'], 'tester@gmail.com')
    
    def test_login(self):
        login_creds = {
            "email": "tester@gmail.com",
            "password": '123'
        }
        response = self.client.post('/customers/login', json=login_creds)
        self.assertEqual(response.status_code, 200)
        
        data = response.get_json()
        self.assertIn('auth_token', data)
  
    def test_delete(self):
        headers = {'authorization': "bearer " + self.token}
        response = self.client.delete('/customers', headers=headers)
        self.assertEqual(response.status_code, 201)
        
        data = response.get_json()
        self.assertEqual(data['message'], 'succesfully deleted user 1')

if __name__ == '__main__':
    unittest.main()