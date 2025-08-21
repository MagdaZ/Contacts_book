from contacts.contact import Contact
from contacts.contacts import Contacts

def run_app():
    """
    Run the interactive console application for managing contacts.

    Provides a menu-driven interface to manage a contacts book:
        1. Add a new contact
        2. Remove an existing contact
        3. Edit a contact's details
        4. Show all contacts
        5. Search for contacts by name and/or surname
        6. Save contacts to a CSV file and exit

    Contacts are loaded from 'contacts.csv' at startup if the file exists.
    """
    contacts_book = Contacts()
    try:
        contacts_book.load_from_csv()
    except FileNotFoundError:
        print("CSV file not found - let's start from the beginning")

    while True:
        print("\n--- MENU ---")
        print("1. Add contact")
        print("2. Remove contact")
        print("3. Edit contact")
        print("4. Show all contacts")
        print("5. Find contact")
        print("6. Save and exit")

        choice = input("Choose option: ")

        if choice == "1":
            # Add a new contact
            while True:
                name = input("Name: ").strip()
                if name:
                    break
                print("Name cannot be empty!")

            while True:
                surname = input("Surname: ").strip()
                if surname:
                    break
                print("Surname cannot be empty!")
            mobile = input("Enter phone number: ").strip() or None
            email = input("Enter email address: ").strip() or None
            contacts_book.add_contact(Contact(name, surname, mobile, email))
            print(f"Contact added: {name} {surname}")

        elif choice == "2":
            # Remove an existing contact
            name = input("Enter the name of the contact you want to remove: ").strip()
            surname = input("Enter the surname of the contact you want to remove: ").strip()
            removed = contacts_book.remove_contact(name=name, surname=surname)
            if removed:
                print("Contact removed.")
            else:
                print("Contact not found")

        elif choice == "3":
            # Edit an existing contact
            name = input("Enter the name of the contact you want to edit: ").strip()
            surname = input("Enter the surname of the contact you want to edit: ").strip()
            matches = contacts_book.find_contacts(name=name, surname=surname)
            if not matches:
                print("Contact not found")
                continue
            contact = matches[0]
            new_name = input(f"New name [{contact.name}]: ").strip() or contact.name
            new_surname = input(f"New surname [{contact.surname}]: ").strip() or contact.surname
            new_mobile = input(f"New phone number [{contact.mobile}]: ").strip() or contact.mobile
            new_email = input(f"New email address [{contact.email}]: ").strip() or contact.email
            try:
                contacts_book.edit_contact(contact, new_name, new_surname, new_mobile, new_email)
            except ValueError as e:
                print(f"Contact editing error: {e}")

        elif choice == "4":
            # Show all contacts
            for c in contacts_book.list_contacts():
                print(c)

        elif choice == "5":
            # Search contacts by name/surname (partial match supported)
            search_name = input("Enter name: ").strip()
            search_surname = input("Enter surname: ").strip()
            results = contacts_book.find_contacts_partial(search_name, search_surname)
            if not results:
                print("Contact not found")
            for c in results:
                print(c)

        elif choice == "6":
            # Save contacts to CSV and exit the application
            contacts_book.save_to_csv()
            print("Contacts saved.")
            break

        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    run_app()

