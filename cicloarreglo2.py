import random

def lanzar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    return dado1, dado2

nombre=input("Ingrese el nombre del jugador:")
lanzamientos=int(input("Ingrese el numero de lanzamiento:"))

His_lan = []
presadas=0                      #variables que inician desde 0
c56=0
pate_perro=0

for i in range (lanzamientos): #se repite depende del valor de "lanzamientos"
    resultado=lanzar_dados()
    His_lan.append(resultado)#agrega resultado final

    dado1, dado2 = resultado#los valores de los dos dados 
    if dado1 == dado2: 
        presadas +=1
    elif (dado1 + dado2 ==11):
        c56 +=1
    elif (dado1 + dado2 ==3):
        pate_perro +=1


porcentaje_presadas = (presadas / lanzamientos) * 100
porcentaje_c56 = (c56 / lanzamientos) * 100
porcentaje_pate_perro = (pate_perro / lanzamientos) * 100
print(f"Presadas: {porcentaje_presadas:.2f}%")#tipo float muestra 2 decimales 
print(f"c56: {porcentaje_c56:.2f}%")
print(f"pate_perro: {porcentaje_pate_perro:.2f}%")