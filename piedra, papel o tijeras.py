"""JUEGO PIEDRA PAPEL   o TIJERA"""

import random

opciones = ["piedra", "papel", "tijera"]

usuario = input("Elige piedra, papel o tijera:").lower()
computadora = random.choice(opciones)

print(f"Tú elegiste: {usuario}")
print(F"La computadora eligió: {computadora}")

if usuario == computadora:
    print("Empate!!")
elif usuario == "piedra" and computadora == "tijera":
    print("¡Ganaste!")
elif usuario == "papel" and computadora == "piedra":
    print("¡Ganaste!")
elif usuario == "tijera" and computadora == "papel":
    print("¡Ganaste!")

else:
    print("¡Perdiste!")