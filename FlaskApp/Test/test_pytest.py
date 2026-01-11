import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_getuser(client):
    response = client.get('/users')
    assert response.status_code == 200
    data = response.get_json()
    print(data)
    assert data is not None
    assert len(data) == 4

def test_user_not_found(client):
    """Test GET /users/999 (non-existent user)"""
    response = client.get('/users/999')
    
    assert response.status_code == 404
    
    data = response.get_json()
    assert "error" in data



@pytest.mark.parametrize("user_id,expected_name", [
    (1, "Alice"),
    (2, "Bob"),
    (3, "Charlie"),
    (4, "Diana"),
])
def test_multiple_users(client, user_id, expected_name):
    """
    Test all users with one test function
    
    Note: Both 'client' and 'user_id', 'expected_name' are passed:
    - client: from the fixture
    - user_id, expected_name: from parametrize
    """
    response = client.get(f'/users/{user_id}')
    
    data = response.get_json()
    assert data["name"] == expected_name

def test_user_has_all_fields(client):
    """
    Test that user object has all required fields
    
    'client' here is the test client from the fixture above.
    You use it just like a regular variable!
    """
    response = client.get('/users/1')
    
    data = response.get_json()
    
    # Check all required fields exist
    assert "name" in data
    assert "age" in data
    assert "role" in data
    assert "department" in data
    assert "email" in data
def test_response_is_json(client):
    """Test that response is JSON format"""
    response = client.get('/users')
    
    assert response.content_type == 'application/json'
