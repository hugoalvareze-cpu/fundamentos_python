

def factorial(n):
    
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado


def productoria(lista):
    
    resultado = 1
    for elemento in lista:
        resultado *= elemento
    return resultado


def calcular(**kwargs):
   
    for nombre, valor in kwargs.items():
        if "fact" in nombre:  
            print(f"El factorial de {valor} es {factorial(valor)}")
        elif "prod" in nombre:  
            print(f"La productoria de {valor} es {productoria(valor)}")


calcular(fact=5)
calcular(prod=[4, 6, 7, 4, 3])
calcular(fact=6)
calcular(fact=2,)
calcular(prod=[3, 5, 4, 1, 8])


