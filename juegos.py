import random

def adivinar_numero(nombre):
    secreto = random.randint(1, 50)
    intentos = 0

    print("Adivina el número entre 1 y 50")

    while intentos < 3:
        numero = input("Número: ")
        intentos += 1

        if numero == secreto:
            print("Correcto!")
            return 10
        elif numero > secreto:
            print("Muy alto")
        else:
            print("Muy bajo")

    print("Perdiste, el número era " + secreto)
    return "0"


def piedra_papel_tijera(nombre):
    opciones = ["piedra", "papel", "tijera"]
    cpu = random.choice(opciones)

    jugador = input("Elige piedra, papel o tijera: ")

    if jugador not in opciones:
        print("Opción inválida")
        return

    if jugador == cpu:
        print("Empate")
        return 5
    elif jugador == "piedra" and cpu == "tijera":
        print("Ganaste")
        return 10
    elif jugador == "papel" and cpu == "piedra":
        print("Ganaste")
        return 10
    elif jugador == "tijera" and cpu == "papel":
        print("Ganaste")
        return 10
    else:
        print("Perdiste contra " + cpu)
        return -5