def mostrar_puntaje(nombre, puntos):
    print("Jugador:", nombre)
    print("Puntaje total:", puntos)


def guardar_puntaje(nombre, puntos):
    archivo = open("puntajes.txt", "w")

    archivo.write(nombre + "," + puntos + "\n")

    archivo.close


def cargar_puntajes():
    archivo = open("puntajes.txt", "r")
    lineas = archivo.readlines()

    datos = {}

    for linea in lineas:
        nombre, puntos = linea.split(",")
        datos[nombre] = int(puntos)

    return datos