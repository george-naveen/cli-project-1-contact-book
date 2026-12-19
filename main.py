contact = {
    "010-1234-5678": {
        "Name": "Ale",
        "Email": "alice@example.com"
    },
    "010-9876-5432": {
        "Name": "Bob",
        "Email": "bob@example.com"
    }
}

def add_number():
    phone_number = input("Enter Phone Number :")
    Name = input("Name :")
    Email = input("Email :")

    contact[phone_number]={}
    contact[phone_number]["Name"]=Name
    contact[phone_number]["Email"]=Email
    menu()

def find_number(name):
    for x in contact.keys():
        if contact[x]["Name"]==name:
            contact_key=x
            break
    return contact_key
    
def Edit():
    name = input("Enter Name :")
    available = find_number(name)
    if available :
        print(contact[available],"\n")
        edit = input("1. Edit Number\n2. Edit Name\n3 .Edit Email\n Enter Number :")
        if edit=="1":
            Email = contact[available]["Email"]
            del contact[available]
            number = input("Enter new number:")
            contact[number]={}
            contact[number]["Name"]=name
            contact[number]["Email"]=Email
            print(f"Updated details ---> {contact[number]["Name"]}  | {number}  |  {contact[number]["Email"]} ")
        elif edit=="2":
            contact[available]["Name"]=input("Enter new name :")
            print(f"Updated details ---> {contact[available]["Name"]}  | {available}  |  {contact[available]["Email"]} ")
        elif edit=="2":
            contact[available]["Email"]=input("Enter new Email :")
            print(f"Updated details ---> {contact[available]["Name"]}  | {available}  |  {contact[available]["Email"]} ")
            
           
    menu()
    

def Delete():
    name = input("Enter Name :")
    available = find_number(name)
    if available:
        del contact[available]
    menu()

def menu():
    print("\n-------menu------\n1. Add number\n2. Edit number\n3. View List\n4. Delete Number\n5. Exit \n-------------\n")
    input1 = int(input("\nEnter your Number:"))
    if input1 == 1:
        add_number()
    elif input1 == 2:
        Edit()
    elif input1==3:
        for x in contact.keys():
            print(contact[x]["Name"]  ,  x  , contact[x]["Email"] )  
        menu()
    elif input1 == 4:
       Delete()
    elif input1==5:
        print("Done")

menu()





