from contacts.contact import Contact
from contacts.contacts import Contacts

def main():

    contacts_book = Contacts()
    try:
        contacts_book.load_from_csv()
    except FileNotFoundError:
        print("CSV file not found - let's start from the beginning")




    print("All contacts:")
    for c in contacts_book.list_contacts():
        print(c)


    anna = contacts_book.find_contacts(name="Anna", surname="Nowak")[0]
    contacts_book.edit_contact(anna, email="anna.nowak@example.com")

    jan_nowak = contacts_book.find_contacts(name="Jan", surname="Nowak")[0]
    contacts_book.edit_contact(jan_nowak, email="jan.nowak@example.com")


    print("All contacts after update:")
    for c in contacts_book.list_contacts():
        print(c)


    print("\nContacts with name: 'Jan':")
    for c in contacts_book.find_by_name("Jan"):
        print(c)

    print("\nContacts with surname: 'Nowak':")
    for c in contacts_book.find_by_surname("Nowak"):
        print(c)

    contacts_book.save_to_csv()
if __name__ == "__main__":
    main()
