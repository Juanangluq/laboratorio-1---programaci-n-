import random #importa libreria para numeros

def lanzar_dados():#funcion del programa
    dado1 = random.randint(1, 6)#elige un numero aleatorio de 1-6 en el dado 1
    dado2 = random.randint(1, 6)
    return dado1, dado2#retorna los valores de los dos dados aleatoriamente

print(lanzar_dados())#imprime en pantalla los valores 