from services import (
    agregar_producto,
    ver_productos,
    actualizar_producto,
    eliminar_producto
)

def menu():
    print("\n--- TIENDA ---")
    print("1. Agregar producto")
    print("2. Ver productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_producto()
        menu()

    elif opcion == "2":
        ver_productos()
        menu()

    elif opcion == "3":
        actualizar_producto()
        menu()

    elif opcion == "4":
        eliminar_producto()
        menu()

    elif opcion == "5":
        print("👋 Saliendo...")

    else:
        print("❌ Opción inválida")
        menu()


if __name__ == "__main__":
    menu()