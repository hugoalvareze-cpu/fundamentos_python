
import sys

archivo = sys.argv[1]
with open(archivo) as file:
    texto=file.read()


caracteres_distintos = set(texto)
num_caracteres = len(caracteres_distintos)


palabras = texto.split()
palabras_distintas = set(palabras)
num_palabras = len(palabras_distintas)


print(f"El número de caracteres distintos es: {num_caracteres}")
print(f"El número de palabras distintas es: {num_palabras}")
