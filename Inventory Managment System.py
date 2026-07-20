class Product:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Quantity: {self.quantity}")
        print(f"Price: ${self.price:.2f}")


class Inventory:
    def __init__(self):
        self.products = []

    def display_inventory(self):
        if len(self.products) == 0:
            print("Inventory is empty.")
        else:
            for product in self.products:
                product.display_info()
                print("----------------")

    def search_product(self, product_name):
        for product in self.products:
            if product.name.lower() == product_name.lower():
                return product

        return None


def introduction():
    print("----- Steven's Inventory Management System -----")
    print("Press ENTER to continue")
    input()


def menu():
    print("1. Add product")
    print("2. View products")
    print("3. Update quantity")
    print("4. Remove product")
    print("5. Search product")
    print("6. Low stock alert")
    print("7. Quit")


def new_line():
    print("\n************************\n")


inventory = Inventory()

introduction()

user_choice = ""

while user_choice != "7":

    menu()
    user_choice = input("Select from the menu: ").strip()

    # Option 1: Add products
    if user_choice == "1":

        add_more = "y"

        while add_more == "y":

            user_product = input("Product: ").strip()

            while user_product == "":
                print("Product name cannot be empty.")
                user_product = input("Product: ").strip()

            existing_product = inventory.search_product(user_product)

            if existing_product is not None:
                print("That product is already in the inventory.")
                add_more = input(
                    "Would you like to add another product? (y/n): "
                ).lower()
                continue

            while True:
                user_quantity = input("How many do you have: ").strip()

                if user_quantity.isdigit():
                    user_quantity = int(user_quantity)
                    break
                else:
                    print("Quantity must be a whole number.")

            while True:
                try:
                    user_price = float(
                        input("How much did each cost: $")
                    )

                    if user_price <= 0:
                        print("Price must be greater than 0.")
                    else:
                        break

                except ValueError:
                    print("Price must be a valid number.")

            new_product = Product(
                user_product,
                user_quantity,
                user_price
            )

            inventory.products.append(new_product)

            print("\nProduct added successfully!")

            add_more = input(
                "\nWould you like to add another product? (y/n): "
            ).lower()

        new_line()

    # Option 2: View products
    elif user_choice == "2":
        new_line()
        print("Current Product Information")
        print("---------------------------")
        inventory.display_inventory()
        new_line()

    # Option 3: Update quantity
    elif user_choice == "3":
        new_line()

        if len(inventory.products) == 0:
            print("Inventory is empty.")
        else:
            update_more = "y"

            while update_more == "y":

                product_name = input(
                    "Enter the product you want to update: "
                ).strip()

                found_product = inventory.search_product(product_name)

                if found_product is None:
                    print("Product was not found.")

                else:
                    print(
                        f"Current quantity: "
                        f"{found_product.quantity}"
                    )

                    while True:
                        new_quantity = input(
                            "Enter the new quantity: "
                        ).strip()

                        if new_quantity.isdigit():
                            found_product.quantity = int(new_quantity)
                            print("Quantity updated successfully!")
                            break
                        else:
                            print(
                                "Quantity must be a whole number."
                            )

                update_more = input(
                    "Would you like to update another product? "
                    "(y/n): "
                ).lower()

        new_line()

    # Option 4: Remove product
    elif user_choice == "4":
        new_line()

        if len(inventory.products) == 0:
            print("Inventory is empty.")
        else:
            remove_more = "y"

            while remove_more == "y":

                product_name = input(
                    "Enter the product you want to remove: "
                ).strip()

                found_product = inventory.search_product(product_name)

                if found_product is None:
                    print("Product was not found.")

                else:
                    inventory.products.remove(found_product)
                    print(
                        f"{found_product.name} was removed "
                        "successfully!"
                    )

                if len(inventory.products) == 0:
                    print("Inventory is now empty.")
                    break

                remove_more = input(
                    "Would you like to remove another product? "
                    "(y/n): "
                ).lower()

        new_line()

    # Option 5: Search product
    elif user_choice == "5":
        new_line()

        if len(inventory.products) == 0:
            print("Inventory is empty.")
        else:
            search_more = "y"

            while search_more == "y":

                product_name = input(
                    "Enter the product name: "
                ).strip()

                found_product = inventory.search_product(product_name)

                if found_product is None:
                    print("Product was not found.")
                else:
                    print("\nProduct found:")
                    found_product.display_info()

                search_more = input(
                    "\nWould you like to search for another "
                    "product? (y/n): "
                ).lower()

        new_line()

    # Option 6: Low stock alert
    elif user_choice == "6":
        new_line()

        if len(inventory.products) == 0:
            print("Inventory is empty.")
        else:
            while True:
                low_stock_amount = input(
                    "Enter the low-stock quantity: "
                ).strip()

                if low_stock_amount.isdigit():
                    low_stock_amount = int(low_stock_amount)
                    break
                else:
                    print("Quantity must be a whole number.")

            low_stock_found = False

            print("\nLow Stock Products")
            print("------------------")

            for product in inventory.products:
                if product.quantity <= low_stock_amount:
                    product.display_info()
                    print("----------------")
                    low_stock_found = True

            if low_stock_found is False:
                print("There are no low-stock products.")

        new_line()

    # Option 7: Quit
    elif user_choice == "7":
        new_line()
        print("Thank you for using Steven's Inventory Management System!")
        print("Program closed.")

    # Invalid menu option
    else:
        print("\nInvalid option. Please select a number from 1 to 7.\n")
