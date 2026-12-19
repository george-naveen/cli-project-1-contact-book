contact = {
    "01012345678": {
        "Name": "Ale",
        "Email": "alice@example.com"
    },
    "01098765432": {
        "Name": "Bob",
        "Email": "bob@example.com"
    }
}
def find_number(name):
    for key, info in contact.items():
        if info["Name"].lower() == name.lower():
            return key
    return None

def search_name():
    name = input("Enter Name to search: ").strip()
    key = find_number(name)
    if key:
        print(f"Found ---> {contact[key]['Name']} | {key} | {contact[key]['Email']}")
    else:
        print("Contact not found.")

def add_number():
    phone_number = input("Enter Phone Number: ").strip()
    if not phone_number.isdigit():
        print("\nInvalid input: Phone number must contain only digits.")
        return

    if phone_number in contact:
        print(f"This number already exists ---> {contact[phone_number]['Name']} | {phone_number} | {contact[phone_number]['Email']}")
        return

    name = input("Name: ").strip()
    email = input("Email: ").strip()
    if not name or not email:
        print("Name and Email cannot be empty.")
    else:
        contact[phone_number] = {
            "Name": name,
            "Email": email
        }
        print("Contact added successfully!")

def edit():
    name = input("Enter Name to edit: ").strip()
    available = find_number(name)
    if not available:
        print("Contact not found.")
        return

    print(contact[available], "\n")
    choice = input("1. Edit Number\n2. Edit Name\n3. Edit Email\nEnter Choice: ").strip()
    
    if choice == "1":
        new_number = input("Enter new number: ").strip()
        if not new_number.isdigit():
            print("Invalid phone number.")
            return
        if new_number in contact and new_number != available:
            print("That number already belongs to another contact.")
            return
        contact[new_number] = contact.pop(available)
        print(f"Updated details ---> {contact[new_number]['Name']} | {new_number} | {contact[new_number]['Email']}")
        
    elif choice == "2":
        new_name = input("Enter new name: ").strip()
        if new_name:
            contact[available]["Name"] = new_name
            print(f"Updated details ---> {contact[available]['Name']} | {available} | {contact[available]['Email']}")
            
    elif choice == "3":
        new_email = input("Enter new Email: ").strip()
        if new_email:
            contact[available]["Email"] = new_email
            print(f"Updated details ---> {contact[available]['Name']} | {available} | {contact[available]['Email']}")
    else:
        print("Invalid edit choice.")

def delete():
    name = input("Enter Name to delete: ").strip()
    available = find_number(name)
    if available:
        del contact[available]
        print(f"{name} deleted.")
    else:
        print("Contact not found.")

def menu():
    while True:
        print("\n------- Menu ------\n1. Add number\n2. Edit contact\n3. View List\n4. Delete contact\n5. Search by name\n6. Exit\n-------------------")
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            add_number()
        elif choice == "2":
            edit()
        elif choice == "3":
            if not contact:
                print("Contact list is empty.")
            for number, info in contact.items():
                print(f"{info['Name']} | {number} | {info['Email']}")
        elif choice == "4":
            delete()
        elif choice == "5":
            search_name()
        elif choice == "6":
            print("---- Exit ----")
            break
        else:
            print("\nInvalid input........")

menu()
