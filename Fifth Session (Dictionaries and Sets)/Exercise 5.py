products = {
    "Laptop": 15,
    "Phone": 25,
    "Headphone": 8
}

prices = {
    "Laptop": 50000000,
    "Phone": 25000000,
    "Headphone": 3000000
}

while True:

    print("1. Show Products")
    print("2. Sell Product")
    print("3. Calculate Total Value")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":

        for name, count in products.items():
            print(name, count)

    elif choice == "2":

        name = input("Product name: ")
        amount = int(input("Amount: "))

        if name in products:

            if products[name] >= amount:
                products[name] -= amount
                print("Sale completed!")
            else:
                print("Not enough products")

        else:
            print("Product not found")

    elif choice == "3":

        total = 0

        for name, count in products.items():
            total += count * prices[name]

        print("Total value:", total)

    elif choice == "4":

        break
