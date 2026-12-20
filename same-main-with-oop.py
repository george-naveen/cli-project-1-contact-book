class Contact:
    def __init__(self, phone, name, email):
        phone = phone.strip()
        name = name.strip()
        email = email.strip()

        if not phone.isdigit():
            raise ValueError("Invalid input: Phone number must contain only digits.")
        if not name or not email:
            raise ValueError("Name and Email cannot be empty.")

        self.phone = phone
        self.name = name
        self.email = email

    def update_email(self, new_email):
        new_email = new_email.strip()
        if not new_email:
            raise ValueError("Email cannot be empty.")
        self.email = new_email

    def format_line(self):
        return f"{self.name} | {self.phone} | {self.email}"


class ContactBook:
    def __init__(self, initial_contacts=None):
        self.contacts = {}
        defaults = initial_contacts if initial_contacts is not None else [
            Contact("01012345678", "Ale", "alice@example.com"),
            Contact("01098765432", "Bob", "bob@example.com"),
        ]
        for contact in defaults:
            self.contacts[contact.phone] = contact

    def find_by_name(self, name):
        target = name.strip().lower()
        for contact in self.contacts.values():
            if contact.name.lower() == target:
                return contact
        return None

    def get_by_phone(self, phone):
        return self.contacts.get(phone.strip())

    def add_contact(self, phone, name, email):
        phone_clean = phone.strip()
        existing = self.get_by_phone(phone_clean)
        if existing:
            return False, f"This number already exists ---> {existing.format_line()}"

        try:
            contact = Contact(phone_clean, name, email)
        except ValueError as exc:
            return False, str(exc)

        self.contacts[contact.phone] = contact
        return True, "Contact added successfully!"

    def search_by_name(self, name):
        contact = self.find_by_name(name)
        if not contact:
            return None
        return f"Found ---> {contact.format_line()}"

    def edit_number(self, current_name, new_number):
        contact = self.find_by_name(current_name)
        if not contact:
            return False, "Contact not found."

        new_number = new_number.strip()
        if not new_number.isdigit():
            return False, "Invalid phone number."

        other = self.get_by_phone(new_number)
        if other and other is not contact:
            return False, "That number already belongs to another contact."

        old_phone = contact.phone
        del self.contacts[old_phone]
        contact.phone = new_number
        self.contacts[new_number] = contact
        return True, f"Updated details ---> {contact.format_line()}"

    def edit_name(self, current_name, new_name):
        contact = self.find_by_name(current_name)
        if not contact:
            return False, "Contact not found."

        new_name = new_name.strip()
        if not new_name:
            return False, "Name cannot be empty."

        contact.name = new_name
        return True, f"Updated details ---> {contact.format_line()}"

    def edit_email(self, current_name, new_email):
        contact = self.find_by_name(current_name)
        if not contact:
            return False, "Contact not found."

        try:
            contact.update_email(new_email)
        except ValueError as exc:
            return False, str(exc)

        return True, f"Updated details ---> {contact.format_line()}"

    def delete_contact(self, name):
        contact = self.find_by_name(name)
        if not contact:
            return False, "Contact not found."

        del self.contacts[contact.phone]
        return True, f"{name} deleted."

    def list_contacts(self):
        return [contact.format_line() for contact in self.contacts.values()]


def edit_menu(book):
    name = input("Enter Name to edit: ").strip()
    contact = book.find_by_name(name)
    if not contact:
        print("Contact not found.")
        return

    print(contact.format_line(), "\n")
    choice = input("1. Edit Number\n2. Edit Name\n3. Edit Email\nEnter Choice: ").strip()

    if choice == "1":
        new_number = input("Enter new number: ").strip()
        _, message = book.edit_number(name, new_number)
        print(message)
    elif choice == "2":
        new_name = input("Enter new name: ").strip()
        _, message = book.edit_name(name, new_name)
        print(message)
    elif choice == "3":
        new_email = input("Enter new Email: ").strip()
        _, message = book.edit_email(name, new_email)
        print(message)
    else:
        print("Invalid edit choice.")


def menu():
    book = ContactBook()

    while True:
        print(
            "\n------- Menu ------\n"
            "1. Add number\n"
            "2. Edit contact\n"
            "3. View List\n"
            "4. Delete contact\n"
            "5. Search by name\n"
            "6. Exit\n"
            "-------------------"
        )
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            phone = input("Enter Phone Number: ").strip()
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            _, message = book.add_contact(phone, name, email)
            print(message)
        elif choice == "2":
            edit_menu(book)
        elif choice == "3":
            rows = book.list_contacts()
            if not rows:
                print("Contact list is empty.")
            for row in rows:
                print(row)
        elif choice == "4":
            name = input("Enter Name to delete: ").strip()
            _, message = book.delete_contact(name)
            print(message)
        elif choice == "5":
            name = input("Enter Name to search: ").strip()
            result = book.search_by_name(name)
            print(result if result else "Contact not found.")
        elif choice == "6":
            print("---- Exit ----")
            break
        else:
            print("\nInvalid input........")


if __name__ == "__main__":
    menu()