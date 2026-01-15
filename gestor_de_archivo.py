import csv
import json
import os
import time


def guardar_txt():
    print("\n----------GUARDAR EN TXT-----------------")
    mensaje = input("ingrese su mensaje: ")

    with open("archivo_txt.txt", "w") as archivo:
        archivo.write(mensaje)
        print("mensaje escrito con exito en TXT")


guardar_txt()


def guardar_csv():
    datos = [
        {"nombre", "edad", "ciudad"},
        {"cleopatra", "25", "sahara"}
    ]

    with open("archivos_csv.csv", "w", newline="") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerows(datos)
        print("datos guardados exitosamente en csv.")

    
def guardar_json():
    print("\n-----GUARDAR A JSON----")

    diccionario = {
        "producto": "laptop",
        "precio": 1200,
        "disponible": True,
        "especificaciones": {
            "ram": "16GB",
            "disco": "512GB SSD"
        }
    }

    with open("archivo_dat.json", "w") as archivo:
        json.dump(diccionario, archivo, indent=4)
        print("Datos guardado en JSON.")


def leer_archivos():
    print("\n--------LEYENDO CONTENIDOS--------")

    print("\n--------ARCHIVOS TXT--------")
    if os.path.exists("archivo_txt.txt"):
        with open("artchivo_txt.txt", "r") as archivo:
            contenido = archivo.read()

            print(contenido)
    else:
        print("El archivo TXT no existe")

    print("\n--------ARCHIVO CSV--------")
    if os.path.exists("archivo_csv.csv"):
        with open("archivo_csv.csv", "r") as archivo:
            lector = csv.reader(archivo)

        for fila in lector:
            print(fila)

    else:
        print("el archivo CSV no existe")

    print("\n----------ARCHIVO JSON-----------")
    if os.path.exists("archivo_data.json"):
        with open("aarchivo_data.json", "r") as archivo:
            data_json = json.load(archivo)

            print(data_json)
    else:
        print("el archivo JSON no existe")


def menu():
    while True:
        print("\n------GESTOR DE ARCHIVOS------")
        print("1. escribir en txt")
        print("2. escribir en csv")
        print("3. escribir en json")
        print("4. leer archivos")
        print("0. salir")

        opcion = int(input("seleccione una opcion: "))

        if opcion == 1:
            guardar_txt()
        elif opcion == 2:
            guardar_csv()
        elif opcion == 3:
            guardar_json()
        elif opcion == 4:
            leer_archivos()
        elif opcion == 0:
            print("saliendo del programa.......")
            time.sleep(3)
            break
        else:
            print("opcion no valida. intenta de nuevo")


menu()