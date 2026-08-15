import random

opciones = ["piedra", "papel", "tijera"]

print("---------CACHIPUN!---------")
jugador = input("Elige piedra, papel o tijera: ").lower()


if jugador not in opciones:
    print("INCORRECTO. Debes ser piedra, papel o tijera. INTENTA DE NUEVO")
else:
    computador = random.choice(opciones)
    print(f"Tú jugaste: {jugador.capitalize()}")
    print(f"Computador jugó: {computador.capitalize()}")


    if jugador == computador:
        print("EMPATE!")
    elif (jugador == "piedra" and computador == "tijera") or \
         (jugador == "papel" and computador == "piedra") or \
         (jugador == "tijera" and computador == "papel"):
        print("GANASTE!!")
    else:
        print("PERDEDOR")
