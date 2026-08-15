import sys



sol = float(sys.argv[1])
peso_argentino = float(sys.argv[2])
dolar_americano = float(sys.argv[3])
pesos_chilenos = float(sys.argv[4])

print(f"los {pesos_chilenos} pesos equivalen a:")
print(f" {(sol * pesos_chilenos)} soles")
print(f" {(peso_argentino * pesos_chilenos )} pesos argentinos")
print(f" {(dolar_americano * pesos_chilenos)} dolares americanos")
