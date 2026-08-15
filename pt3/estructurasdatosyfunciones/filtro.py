import sys


productos = {
    'Notebook': 700000,
    'Teclado': 25000,
    'Mouse': 12000,
    'Monitor': 250000,
    'Escritorio': 135000,
    'Tarjeta de Video': 1500000
    }

print("----lista de productos----\n")

for producto, precio in productos.items():
    print(f"{producto}: ${precio:,}")


print("----lista de productos umbral----\n")



def filtrar_productos(productos, umbral, condicion="mayor"):
    if condicion == "mayor":
        filtrados = {k: v for k, v in productos.items() if v > umbral}
        mensaje = "Los productos mayores al umbral son: "
    elif condicion == "menor":
        filtrados = {k: v for k, v in productos.items() if v < umbral}
        mensaje = "Los productos menores al umbral son: "
    else:
        print("En este momento, no es una operación válida.")
        return

    nombres = ', '.join(filtrados.keys())
    print(f"{mensaje}{nombres}")

umbral = int(sys.argv[1])
condicion = sys.argv[2]


#for producto, precio in precios.items():
    #if precio >= umbral:
        #print(f"{producto}: ${precio:,}")

#mayores_al_umbral = {producto: precio for producto, precio in precios.items() if precio > umbral}
#print(mayores_al_umbral)




