import random

# Solicitar el nombre del jugador
nombre = input("Ingrese el nombre del jugador: ")

# Función para lanzar los dados
def lanzar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    return dado1, dado2

# Lanzamiento de los dados
dado1, dado2 = lanzar_dados()

print("Dado 1:", dado1)
print("Dado 2:", dado2)

# Verificar si obtuvo presadas (dobles)
if dado1 == dado2:
    print(f"Felicitaciones {nombre} Puedes sacar una ficha")
else:
    print("Turno del siguiente jugador")
