import random

def lanzar_dados():#define funcion
    dado1 = random.randint(1, 6)#saca un valor de 1-6 en el dado
    dado2 = random.randint(1, 6)
    return dado1, dado2#retorna valores de ambos

nombre=input("Ingrese el nombre del jugador:")#pide info al usuario
lanzamientos=int(input("Ingrese el numero de lanzamiento:"))#ingresar un valor entero

His_lan = [] 

for i in range (lanzamientos):#se repite la cantidad de veces que valga la variable "lanzamientos"
    resultado=lanzar_dados()
    His_lan.append(resultado)#append agrega el resultado al final de la lista 
print(f"resultado para {nombre}")#nombre puede ser el valor 
print(His_lan) 