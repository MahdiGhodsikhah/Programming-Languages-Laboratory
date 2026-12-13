contacts = {}

while True:

    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":

        name = input("Enter name: ")
        phone = input("Enter phone: ")

        contacts[name] = phone

        print("Contact added!")

    elif choice == "2":

        name = input("Enter name: ")

        print(contacts.get(name, "Not Found"))

    elif choice == "3":

        break
