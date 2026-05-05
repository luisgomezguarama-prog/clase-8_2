import juegos
import utils

print("=== ARCADE PYTHON ===")

nombre = input("Ingresa tu nombre: ")
puntos_totales = 0

while True:
    print("\n1. Adivina el número")
    print("2. Piedra, Papel o Tijera")
    print("3. Ver puntaje")
    print("4. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == 1:
        puntos = juegos.adivinar_numero(nombre)
        puntos_totales += puntos
    elif opcion == "2":
        puntos = juegos.piedra_papel_tijera(nombre)
        puntos_totales = puntos_totales + puntos
    elif opcion == "3":
        utils.mostrar_puntaje(nombre, puntos_totales)
    elif opcion == "4":
        print("Adiós", nombre)
        break
    else:
        print("Opción inválida")

utils.guardar_puntaje(nombre, puntos_totales)