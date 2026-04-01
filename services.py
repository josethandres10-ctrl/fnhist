from data import read_data, save_data, add_row

# ---------------------------
# VALIDATIONS (without while True)
# ---------------------------
def ask_price():
    try:
        price = float(input("Price: "))
        if price < 0:
            print("❌ Price cannot be negative")
            return ask_price()
        return price
    except:
        print("❌ Enter a valid number")
        return ask_price()


def ask_quantity():
    try:
        quantity = int(input("Quantity: "))
        if quantity < 0:
            print("❌ Quantity cannot be negative")
            return ask_quantity()
        return quantity
    except:
        print("❌ Enter a valid number")
        return ask_quantity()


def continue_prompt():
    choice = input("Do you want to perform another operation? (yes/no): ").lower()
    if choice == "yes":
        menu()
    elif choice == "no":
        print("👋 Exiting...")
    else:
        print("❌ Invalid option")
        continue_prompt()


# ---------------------------
# MENU
# ---------------------------
def menu():
    print("\n--- STORE ---")
    print("1. Add product")
    print("2. View products")
    print("3. Update product")
    print("4. Delete product")
    print("5. Exit")

    option = input("Select an option: ")

    if option == "1":
        add_product()

    elif option == "2":
        view_products()

    elif option == "3":
        update_product()

    elif option == "4":
        delete_product()

    elif option == "5":
        print("👋 Exiting...")
        return

    else:
        print("❌ Invalid option")

    continue_prompt()


# ---------------------------
# CREATE
# ---------------------------
def add_product():
    name = input("Name: ")

    price = ask_price()
    quantity = ask_quantity()

    total_value = price * quantity

    add_row([name, price, quantity])

    print("✅ Product added")
    print(f"Product: {name} | Price: {price} | Quantity: {quantity} | Total: {total_value}")


# ---------------------------
# READ
# ---------------------------
def view_products():
    rows = read_data()

    if len(rows) <= 1:
        print("📦 There are no products in the store")
        return

    print("\n📋 INVENTORY:")

    for row in rows[1:]:
        name, price, quantity = row
        total_value = float(price) * int(quantity)

        print(f"Product: {name} | Price: {price} | Quantity: {quantity} | Total: {total_value}")


# ---------------------------
# UPDATE
# ---------------------------
def update_product():
    rows = read_data()
    search_name = input("Product to update: ")

    found = False

    for i in range(1, len(rows)):
        if rows[i][0] == search_name:

            print("Enter new data:")
            new_price = ask_price()
            new_quantity = ask_quantity()

            total_value = new_price * new_quantity

            rows[i] = [search_name, new_price, new_quantity]
            found = True

            print(f"Product updated: {search_name} | Total: {total_value}")

    if found:
        save_data(rows)
        print("✅ Product updated")
    else:
        print("❌ Product not found")


# ---------------------------
# DELETE
# ---------------------------
def delete_product():
    rows = read_data()
    search_name = input("Product to delete: ")

    new_rows = [rows[0]]
    deleted = False

    for row in rows[1:]:
        if row[0] != search_name:
            new_rows.append(row)
        else:
            deleted = True

    save_data(new_rows)

    if deleted:
        print("✅ Product deleted")
    else:
        print("❌ Product not found")
