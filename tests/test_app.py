import pytest
from app import app, db

@pytest.fixture
def client():
# This line is indented once (4 spaces) because of the "def" above
app.config['TESTING'] = True
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

with app.test_client() as client:
# This line is indented because of the "with" above
with app.app_context():
# This line is indented even further because of the second "with"
db.create_all()
# This "yield" is back in line with the first "with"
yield client
def test_mechanics_endpoint(client):
"""Test if the mechanics list endpoint returns a 200 status."""
# This line must be indented because it belongs to the function
response = client.get('/mechanics')
assert response.status_code == 200

