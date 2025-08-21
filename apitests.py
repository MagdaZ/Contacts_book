import requests

BASE_URL = "http://127.0.0.1:5000/contacts"

# --- GET: contacts list ---
response = requests.get(BASE_URL)
print("GET /contacts")
print(response.status_code)
print("Wszystkie kontakty: ",response.json())
print("\n" + "-"*50 + "\n")

# --- POST: add new contact ---
new_contact = {
    "name": "Test",
    "surname": "User",
    "mobile": "123456789",
    "email": "testuser@example.com"
}
response = requests.post(BASE_URL, json=new_contact)
print("POST /contacts")
print(response.status_code)
print("Add new contact: ", response.json())
print("\n" + "-"*50 + "\n")

# Get ID for simple contact
contact_id = response.json().get("id")

#Get simple contact
response = requests.get(f"{BASE_URL}/{contact_id}")
print("Simple contact:", response.json())

# --- PUT: edit contact ---
update_data = {
    "mobile": "987654321",
    "email": "updated@example.com"
}
response = requests.put(f"{BASE_URL}/{contact_id}", json=update_data)
print(f"PUT /contacts/{contact_id}")
print(response.status_code)
print("Contact update: ", response.json())
print("\n" + "-"*50 + "\n")

# --- DELETE: remove contact ---
response = requests.delete(f"{BASE_URL}/{contact_id}")
print(f"DELETE /contacts/{contact_id}")
print(response.status_code)
print("Remove contact: ", response.json())
print("\n" + "-"*50 + "\n")

# --- GET: checking if contact is removed ---
response = requests.get(BASE_URL)
print("GET /contacts after removing")
print(response.status_code)
print(response.json())