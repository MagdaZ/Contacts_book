import pytest
import requests

BASE_URL = "http://127.0.0.1:5000/contacts"


@pytest.fixture
def contact_data():
    return {
        "name": "Test",
        "surname": "User",
        "mobile": "123456789",
        "email": "test.user@example.com"
    }


@pytest.fixture
def created_contact(contact_data):
    response = requests.post(BASE_URL, json=contact_data)
    contact_id = response.json()["id"]

    response = requests.get(f"{BASE_URL}/{contact_id}")
    contact = response.json()
    yield contact

    requests.delete(f"{BASE_URL}/{contact_id}")

def test_create_contact(contact_data):
    """Create contact"""
    response = requests.post(BASE_URL, json=contact_data)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["message"] == "Contact added"

    contact_id = data["id"]
    requests.delete(f"{BASE_URL}/{contact_id}")

def test_get_all_contacts(created_contact):
    """Get all contacts"""
    response = requests.get(BASE_URL)
    assert response.status_code == 200
    data = response.json()
    assert any(c["id"] == created_contact["id"] for c in data)

def test_get_single_contact(created_contact):
    """Get a simple contact"""
    contact_id = created_contact["id"]
    response = requests.get(f"{BASE_URL}/{contact_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == contact_id
    assert data["name"] == created_contact["name"]
    assert data["surname"] == created_contact["surname"]
    assert data["mobile"] == created_contact["mobile"]
    assert data["email"] == created_contact["email"]

def test_edit_contact(created_contact):
    """Edit contact"""
    contact_id = created_contact["id"]
    updated_data = {
        "name": "Updated",
        "surname": "User",
        "mobile": "987654321",
        "email": "updated.user@example.com"
    }
    response = requests.put(f"{BASE_URL}/{contact_id}", json=updated_data)
    assert response.status_code == 200
    data = response.json()
    assert data["contact"]["name"] == updated_data["name"]
    assert data["contact"]["mobile"] == updated_data["mobile"]

def test_delete_contact(contact_data):
    """Remove contact"""
    response = requests.post(BASE_URL, json=contact_data)
    contact_id = response.json()["id"]
    response = requests.delete(f"{BASE_URL}/{contact_id}")
    assert response.status_code == 200
    data = response.json()
    assert "Contact removed" in data["message"]

    response = requests.get(f"{BASE_URL}/{contact_id}")
    assert response.status_code == 404