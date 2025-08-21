from flask import Flask, jsonify, request
from contacts.contact import Contact
from contacts.contacts import Contacts

app = Flask(__name__)
contacts_book = Contacts()
try:
    contacts_book.load_from_csv()
except FileNotFoundError:
    print("CSV file not found – let's start from the beginning")
# GET /contacts
@app.route("/contacts", methods=["GET"])
def api_get_contacts():
    return jsonify([{
        "id": c.id,
        "name": c.name,
        "surname": c.surname,
        "mobile": c.mobile,
        "email": c.email
    } for c in contacts_book.list_contacts()])

# GET /contacts/<int:contact_id>
@app.route("/contacts/<int:contact_id>", methods=["GET"])
def api_get_contact(contact_id):
    contact = contacts_book.find_by_id(contact_id)
    if not contact:
        return jsonify({"error": "Contact not found"}), 404
    return jsonify({
        "id": contact.id,
        "name": contact.name,
        "surname": contact.surname,
        "mobile": contact.mobile,
        "email": contact.email
    })

# POST /contacts
@app.route("/contacts", methods=["POST"])
def api_add_contact():
    data = request.get_json()
    try:
        new_contact = Contact(
            name=data.get("name"),
            surname=data.get("surname"),
            mobile=data.get("mobile"),
            email=data.get("email")
        )
        contacts_book.add_contact(new_contact)
        contacts_book.save_to_csv()
        return jsonify({"message": "Contact added", "id": new_contact.id}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

# PUT /contacts/<int:contact_id
@app.route("/contacts/<int:contact_id>", methods=["PUT"])
def api_edit_contact(contact_id):
    contact = contacts_book.find_by_id(contact_id)
    if not contact:
        return jsonify({"error": "Contact not found"}), 404

    data = request.get_json()
    try:
        contacts_book.edit_contact(
            contact,
            name=data.get("name"),
            surname=data.get("surname"),
            mobile=data.get("mobile"),
            email=data.get("email")
        )
        contacts_book.save_to_csv()
        return jsonify({
            "message": "Contact updated",
            "contact": {
                "id": contact.id,
                "name": contact.name,
                "surname": contact.surname,
                "mobile": contact.mobile,
                "email": contact.email
            }
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

# DELETE /contacts/<int:index>
@app.route("/contacts/<int:contact_id>", methods=["DELETE"])
def api_delete_contact(contact_id):
    contact = next((c for c in contacts_book.list_contacts() if c.id == contact_id), None)
    if not contact:
        return jsonify({"error": "Contact not found"}), 404

    contacts_book.remove_contact(contact=contact)
    contacts_book.save_to_csv()
    return jsonify({"message": "Contact removed"})


if __name__ == "__main__":
    app.run(debug=True)