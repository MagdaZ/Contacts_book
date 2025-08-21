import pytest
from contacts.contact import Contact
from contacts.contacts import Contacts


@pytest.fixture
def sample_contacts():
    from contacts.contact import Contact
    Contact._id_counter = 1  # counter reset

    contacts_book = Contacts()
    contacts_book.add_contact(Contact("Jan", "Kowalski", "123456789", "jan@example.com"))
    contacts_book.add_contact(Contact("Anna", "Nowak", "987654321"))
    contacts_book.add_contact(Contact("Jan", "Nowak", "555555555"))
    return contacts_book

def test_add_contact(sample_contacts):
    """Add contact"""
    contacts = sample_contacts.list_contacts()
    assert len(contacts) == 3
    assert contacts[0].name == "Jan"
    assert contacts[1].email is None
    assert contacts[2].mobile == "555555555"

def test_valid_contact():
    """Checking if contact is valid"""
    contact = Contact("John", "Doe", "123456789", "john.doe@example.com")
    assert contact.name == "John"
    assert contact.surname == "Doe"
    assert contact.mobile == "123456789"
    assert contact.email == "john.doe@example.com"

@pytest.mark.parametrize("name,surname,mobile,email", [
    ("", "Doe", "123456789", "john.doe@example.com"),             # empty name
    ("John", "", "123456789", "john.doe@example.com"),            # empty surname
    ("John", "Doe", "abc123", "john.doe@example.com"),            # incorrect phone
    ("John", "Doe", "123456789", "johndoeexample.com"),           # incorrect email
    ("John", "Doe", "123456789", "john.doe@com"),                 # incorrect email
])
def test_invalid_contact(name, surname, mobile, email):
    """Check invalid contact"""
    with pytest.raises(ValueError):
        Contact(name, surname, mobile, email)

def test_find_by_name(sample_contacts):
    """Find a contact by name"""
    jan_contacts = sample_contacts.find_contacts(name="Jan")
    assert len(jan_contacts) == 2
    assert all(c.name == "Jan" for c in jan_contacts)

def test_find_by_surname(sample_contacts):
    """Find a contact by surname"""
    nowak_contacts = sample_contacts.find_contacts(surname="Nowak")
    assert len(nowak_contacts) == 2
    assert all(c.surname == "Nowak" for c in nowak_contacts)

def test_find_contacts(sample_contacts):
    """Find contact"""
    jannowak_contacts = sample_contacts.find_contacts(name="Jan", surname="Nowak")
    assert len(jannowak_contacts) == 1
    assert all(c.surname == "Nowak" and c.name == "Jan" for c in jannowak_contacts)

def test_find_contacts_partial(sample_contacts):
    """Find a contact with partial name/surname"""
    jan_partial = sample_contacts.find_contacts_partial(name="Ja")
    assert len(jan_partial) == 2
    assert all("Ja" in c.name for c in jan_partial)

    nowak_partial = sample_contacts.find_contacts_partial(surname="Now")
    assert len(nowak_partial) == 2
    assert all("Now" in c.surname for c in nowak_partial)

    jan_nowak_partial = sample_contacts.find_contacts_partial(name="Jan", surname="Now")
    assert len(jan_nowak_partial) == 1
    assert jan_nowak_partial[0].name == "Jan"
    assert jan_nowak_partial[0].surname == "Nowak"

def test_edit_contact_email(sample_contacts):
    """Edit email address"""
    anna = sample_contacts.find_contacts(name="Anna", surname="Nowak")[0]
    assert anna.email is None
    sample_contacts.edit_contact(anna, email="anna.nowak@example.com")
    assert anna.email == "anna.nowak@example.com"

def test_edit_multiple_fields(sample_contacts):
    """Edit multiple fields"""
    jan_nowak = sample_contacts.find_contacts(name="Jan", surname="Nowak")[0]
    sample_contacts.edit_contact(jan_nowak, name="Janek", mobile="999888777", email="jan.nowak@example.com")
    assert jan_nowak.name == "Janek"
    assert jan_nowak.mobile == "999888777"
    assert jan_nowak.email == "jan.nowak@example.com"

def test_list_contacts_returns_str(sample_contacts):
    """Check contacts list"""
    contacts_list = [str(c) for c in sample_contacts.list_contacts()]
    assert any("Jan Kowalski" in c for c in contacts_list)
    assert any("Anna Nowak" in c for c in contacts_list)

def test_remove_contact(sample_contacts):
    """Remove contact"""
    jan = sample_contacts.find_contacts(name="Jan", surname="Kowalski")[0]
    assert jan in sample_contacts.list_contacts()
    sample_contacts.remove_contact(jan)
    assert jan not in sample_contacts.list_contacts()
    assert len(sample_contacts.list_contacts()) == 2

def test_edit_contact_validation(sample_contacts):
    """Validation for editing contact"""
    anna = sample_contacts.find_contacts(name="Anna", surname="Nowak")[0]

    with pytest.raises(ValueError, match="Name cannot be empty"):
        sample_contacts.edit_contact(anna, name=" ")

    with pytest.raises(ValueError, match="Surname cannot be empty"):
        sample_contacts.edit_contact(anna, surname="")

    with pytest.raises(ValueError, match="Incorrect phone number"):
        sample_contacts.edit_contact(anna, mobile="abc123")

    with pytest.raises(ValueError, match="Incorrect email address"):
        sample_contacts.edit_contact(anna, email="incorrect_email")

    sample_contacts.edit_contact(anna, name="Anna Maria", mobile="+48-987-654-321", email="anna@example.com")
    assert anna.name == "Anna Maria"
    assert anna.mobile == "+48-987-654-321"
    assert anna.email == "anna@example.com"