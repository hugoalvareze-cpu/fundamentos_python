ventas = {
    "Enero": 15000,
    "Febrero": 22000,
    "Marzo": 12000,
    "Abril": 17000,
    "Mayo": 81000,
    "junio": 13000,
    "Julio": 21000,
    "agosto": 41200,
    "septiembre": 25000,
    "Octubre": 21500,
    "noviembre": 91000,
    "Diciembre": 21000,   
}

print(f"Diccionario: {ventas}")

mayor = int(input("ingrese valor mayores que:"))



print(f"Valores mayores a {mayor}:")
for mes, valor in ventas.items():
    if valor > mayor:
        print(f"{mes}: {valor}")