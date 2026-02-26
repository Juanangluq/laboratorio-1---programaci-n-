import random

def lanzar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    return dado1, dado2


nombre = input("Ingrese el nombre del jugador: ")
lanzamientos = int(input("Ingrese el numero de lanzamientos: "))

His_lan = []   # Lista para guardar historial
presadas = 0
c56 = 0
pate_perro = 0

for i in range(lanzamientos):
    resultado = lanzar_dados()
    His_lan.append(resultado)

    dado1, dado2 = resultado

    if dado1 == dado2: 
        presadas += 1
    elif (dado1 + dado2) == 11:
        c56 += 1
    elif (dado1 + dado2) == 3:
        pate_perro += 1


# Evitar división por cero
if lanzamientos > 0:
    porcentaje_presadas = (presadas / lanzamientos) * 100
    porcentaje_c56 = (c56 / lanzamientos) * 100
    porcentaje_pate_perro = (pate_perro / lanzamientos) * 100
else:
    porcentaje_presadas = porcentaje_c56 = porcentaje_pate_perro = 0


print("\nJugador:", nombre)
print("Historial de lanzamientos:", His_lan)
print(f"Presadas: {porcentaje_presadas:.2f}%")
print(f"5-6 (suma 11): {porcentaje_c56:.2f}%")
print(f"Pate-perro (suma 3): {porcentaje_pate_perro:.2f}%")


