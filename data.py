import csv
import os

archivo = "inventario.csv"

def crear_archivo():
    if not os.path.exists(archivo):
        with open(archivo, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["nombre", "precio", "cantidad"])


def leer_datos():
    crear_archivo()
    with open(archivo, mode="r") as f:
        reader = csv.reader(f)
        return list(reader) 
    
def guardar_datos(filas):
    with open(archivo, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(filas)


def agregar_dato(fila):
    with open(archivo, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(fila)