
contact = {}
def add_number():
    phone_number = input("Enter Phone Number :")
    Name = input("Name :")
    Email = input("Email :")

    contact[phone_number]={}
    contact[phone_number]["Name"]=Name
    contact[phone_number]["Email"]=Email
    menu()
    

def menu():
    print("1. Add number\n2. Edit number\n3. View List\n4. Delete Number\n5.Exit")
    input1 = int(input("Enter your Number:"))
    if input1 == 1:
        add_number()
    elif input1==3:  
        print(contact)      
    elif input1==5:
        print("Done")

menu()





