from data import leer_datos, guardar_datos, agregar_dato

# ---------------------------
# VALIDACIONES (sin while True)
# ---------------------------
def pedir_precio():
    try:
        precio = float(input("Precio: "))
        if precio < 0:
            print("❌ El precio no puede ser negativo")
            return pedir_precio()
        return precio
    except:
        print("❌ Ingresa un número válido")
        return pedir_precio()


def pedir_cantidad():
    try:
        cantidad = int(input("Cantidad: "))
        if cantidad < 0:
            print("❌ La cantidad no puede ser negativa")
            return pedir_cantidad()
        return cantidad
    except:
        print("❌ Ingresa un número válido")
        return pedir_cantidad()


def desea_continuar():
    opcion = input("¿Deseas hacer otra operación? (si/no): ").lower()
    if opcion == "si":
        menu()
    elif opcion == "no":
        print("👋 Saliendo...")
    else:
        print("❌ Opción inválida")
        desea_continuar()


# ---------------------------
# MENÚ
# ---------------------------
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

    elif opcion == "2":
        ver_productos()

    elif opcion == "3":
        actualizar_producto()

    elif opcion == "4":
        eliminar_producto()

    elif opcion == "5":
        print("👋 Saliendo...")
        return

    else:
        print("❌ Opción inválida")

    desea_continuar()


# ---------------------------
# CREATE
# ---------------------------
def agregar_producto():
    nombre = input("Nombre: ")

    precio = pedir_precio()
    cantidad = pedir_cantidad()

    total = precio * cantidad

    agregar_dato([nombre, precio, cantidad])

    print(f"✅ Producto agregado")
    print(f"Producto: {nombre} | Precio: {precio} | Cantidad: {cantidad} | Total: {total}")


# ---------------------------
# READ
# ---------------------------
def ver_productos():
    filas = leer_datos()

    if len(filas) <= 1:
        print("📦 No hay productos en la tienda")
        return

    print("\n📋 INVENTARIO:")

    for fila in filas[1:]:
        nombre, precio, cantidad = fila
        total = float(precio) * int(cantidad)

        print(f"Producto: {nombre} | Precio: {precio} | Cantidad: {cantidad} | Total: {total}")


# ---------------------------
# UPDATE
# ---------------------------
def actualizar_producto():
    filas = leer_datos()
    nombre_buscar = input("Producto a actualizar: ")

    encontrado = False

    for i in range(1, len(filas)):
        if filas[i][0] == nombre_buscar:

            print("Ingrese los nuevos datos:")
            nuevo_precio = pedir_precio()
            nueva_cantidad = pedir_cantidad()

            total = nuevo_precio * nueva_cantidad

            filas[i] = [nombre_buscar, nuevo_precio, nueva_cantidad]
            encontrado = True

            print(f"Producto actualizado: {nombre_buscar} | Total: {total}")

    if encontrado:
        guardar_datos(filas)
        print("✅ Producto actualizado")
    else:
        print("❌ Producto no encontrado")


# ---------------------------
# DELETE
# ---------------------------
def eliminar_producto():
    filas = leer_datos()
    nombre_buscar = input("Producto a eliminar: ")

    nuevas_filas = [filas[0]]
    eliminado = False

    for fila in filas[1:]:
        if fila[0] != nombre_buscar:
            nuevas_filas.append(fila)
        else:
            eliminado = True

    guardar_datos(nuevas_filas)

    if eliminado:
        print("✅ Producto eliminado")
    else:
        print("❌ Producto no encontrado")