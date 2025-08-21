from os import remove

import re

class Contact:
    """Represents a single contact in the contact book"""
    def __init__(self, name: str, surname: str, mobile: str = None, email: str = None, contact_id: int = None):
        """
        Initialize a new contact.

        Args:
        name
        surname
        mobile
        email
        contact_id
        """
        if not name.strip() or not surname.strip():
            raise ValueError("Name and surname are mandatory.")
        self.name = name
        self.surname = surname

        if mobile and not re.match(r"^\+?\d[\d\-]*$", mobile):
            raise ValueError("Incorrect phone number.")
        self.mobile = mobile

        if email:
            if not re.match(r"[^@]+@[^@]+\.[^@]+", email.strip()):
                raise ValueError("Incorrect email address.")
        self.email = email

        if contact_id is not None:
            self.id = contact_id
        else:
            self.id = Contact._id_counter
            Contact._id_counter += 1

    def __str__(self):
        """Return a human-readable string representation of the contact."""
        return f"{self.name} {self.surname}, mobile: {self.mobile}, email: {self.email}"

    def __repr__(self):
        """Return  string representation of the contact (for debugging)."""
        return f"Contact(name={self.name},surname={self.surname}, mobile={self.mobile}, email={self.email})"