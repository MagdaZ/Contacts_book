from contacts.contact import Contact
import re
import csv

class Contacts:
    """
     A class for managing a collection of contacts.
     Attributes:
        _contacts (list[Contact]): Internal list storing all Contact objects.
    """
    def __init__(self):
        self._contacts = []
        """Initialize an empty contacts list."""

    def add_contact(self,contact: Contact):
        """
        Add a new contact to the list.

        Args:
            contact (Contact): The Contact object to add.
        """
        self._contacts.append(contact)

    def list_contacts(self, full_info: bool = True):
        """
        Return the list of all contacts.

        Args:
            full_info (bool, optional): Currently not used. Defaults to True.

        Returns:
            list[Contact]: List of all contacts.
        """
        return self._contacts

    def find_by_name(self, name: str):
        """
        Find contacts with an exact name match.

        Args:
            name (str): Name to search for.

        Returns:
            list[Contact]: List of contacts matching the name.
        """
        return [c for c in self._contacts if c.name == name]

    def find_by_surname(self, surname: str):
        """
        Find contacts with an exact surname match.

        Args:
            surname (str): Surname to search for.

        Returns:
            list[Contact]: List of contacts matching the surname.
        """
        return [c for c in self._contacts if c.surname == surname]

    def find_contacts(self, name: str = None, surname: str = None):
        """
        Find contacts matching name and/or surname (partial match).

        Args:
            name (str, optional): Name to search for. Defaults to None.
            surname (str, optional): Surname to search for. Defaults to None.

        Returns:
            list[Contact]: List of matching contacts.
        """

        results = self._contacts

        if name:
            results = [c for c in results if name.lower() in c.name.lower()]
        if surname:
            results = [c for c in results if surname.lower() in c.surname.lower()]

        return results

    def find_contacts_partial(self, name: str = None, surname: str = None):
        """
        Similar to find_contacts, explicitly checks for None.

        Args:
            name (str, optional): Name to search for. Defaults to None.
            surname (str, optional): Surname to search for. Defaults to None.

        Returns:
            list[Contact]: List of matching contacts.
        """
        results = self._contacts
        if name is not None:
            results = [c for c in results if name.lower() in c.name.lower()]
        if surname is not None:
            results = [c for c in results if surname.lower() in c.surname.lower()]
        return results

    def remove_contact(self, contact: Contact = None, name: str = None, surname: str = None):
        """
        Remove a contact either by object or by name and surname.

        Args:
            contact (Contact, optional): Contact object to remove. Defaults to None.
            name (str, optional): Name of the contact. Defaults to None.
            surname (str, optional): Surname of the contact. Defaults to None.

        Returns:
            bool: True if contact was removed, False otherwise.

        Raises:
            ValueError: If neither contact nor name+surname provided.
        """
        if contact is not None:
            if contact in self._contacts:
                self._contacts.remove(contact)
                return True
            return False

        elif name is not None and surname is not None:
            for c in self._contacts:
                if c.name == name and c.surname == surname:
                    self._contacts.remove(c)
                    return True
            return False

        else:
            raise ValueError("Provide a contact or name and surname")

    def edit_contact(self, contact: Contact, name: str = None, surname: str = None, mobile: str = None, email: str = None):
        """
        Edit the attributes of a contact.

        Args:
            contact (Contact): The contact to edit.
            name (str, optional): New name. Defaults to None.
            surname (str, optional): New surname. Defaults to None.
            mobile (str, optional): New mobile number. Defaults to None.
            email (str, optional): New email address. Defaults to None.

        Raises:
            ValueError: If any field is invalid (empty name/surname, invalid mobile/email).
        """
        if name is not None:
            if not name.strip():
                raise ValueError("Name cannot be empty")
            contact.name = name

        if surname is not None:
            if not surname.strip():
                raise ValueError("Surname cannot be empty")
            contact.surname = surname

        if mobile is not None:
            if not re.match(r"^\+?\d[\d\-]*$", mobile):
                raise ValueError("Incorrect phone number")
            contact.mobile = mobile

        if email is not None:
            if email and not re.match(r"[^@]+@[^@]+\.[^@]+", email.strip()):
                raise ValueError("Incorrect email address")
            contact.email = email

    def save_to_csv(self, filename="contacts.csv"):
        """
        Save all contacts to a CSV file.

        Args:
            filename (str, optional): Path to CSV file. Defaults to "contacts.csv".
        """
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "name", "surname", "mobile", "email"])
            for c in self._contacts:
                writer.writerow([c.id, c.name, c.surname, c.mobile, c.email or ""])

    def load_from_csv(self, filename="contacts.csv"):
        """
        Load contacts from a CSV file.

        Args:
            filename (str, optional): Path to CSV file. Defaults to "contacts.csv".
        """
        with open(filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            self._contacts = []
            max_id = 0
            for row in reader:
                contact_id = int(row["id"])
                contact = Contact(
                    name=row["name"],
                    surname=row["surname"],
                    mobile=row["mobile"],
                    email=row["email"] if row["email"] else None,
                    contact_id = contact_id
                )
                self._contacts.append(contact)
                if contact_id > max_id:
                    max_id = contact_id
            Contact._id_counter = max_id + 1

    def find_by_id(self, contact_id: int):
        """
        Find a contact by its unique ID.

        Args:
            contact_id (int): ID of the contact.

        Returns:
            Contact | None: Contact object if found, else None.
        """
        for c in self._contacts:
            if c.id == contact_id:
                return c
        return None