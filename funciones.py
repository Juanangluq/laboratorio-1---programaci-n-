import random

def lanzar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    return dado1, dado2


def obtener_lanzamientos_necesarios(valor_objetivo):
    
    if valor_objetivo < 2 or valor_objetivo > 12:
        raise ValueError("El número debe estar entre 2 y 12.")
    
    contador = 0
    

    while True:
        contador += 1
        dado1, dado2 = lanzar_dados()
        suma = dado1 + dado2
        
        #print(f"Lanzamiento {contador}: {dado1} + {dado2} = {suma}")
        
        if suma == valor_objetivo:
            print(f"\n¡Se obtuvo el valor objetivo {valor_objetivo}!")
            return contador


# Programa principal
numero = int(input("Ingrese un número entre 2 y 12: "))
cantidad = obtener_lanzamientos_necesarios(numero)

print(f"\nSe necesitaron {cantidad} lanzamientos para obtener el valor {numero}.")

