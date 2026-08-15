import math

#celocidad de escape de la tierra

gravedad = float(input("Ingrese constante g: \n"))
radio = float(input("Ingrese el radio en kilometros: \n"))



velocidad = math.sqrt (2 * gravedad * (radio * 1000))

print(f'la velocidad de escape es: {velocidad: .1f} [m/s]')


