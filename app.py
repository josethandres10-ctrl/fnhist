from services import (
    add_product,
    view_products,
    update_product,
    delete_product,
    menu
)


def main_menu():
    print("\n--- STORE ---")
    print("1. Add product")
    print("2. View products")
    print("3. Update product")
    print("4. Delete product")
    print("5. Exit")

    option = input("Select an option: ")

    if option == "1":
        add_product()
        main_menu()

    elif option == "2":
        view_products()
        main_menu()

    elif option == "3":
        update_product()
        main_menu()

    elif option == "4":
        delete_product()
        main_menu()

    elif option == "5":
        print("👋 Exiting...")

    else:
        print("❌ Invalid option")
        main_menu()


if __name__ == "__main__":
    main_menu()
