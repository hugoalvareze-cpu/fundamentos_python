peso = float(input("ingrese su peso en kilogramos (kg): \n "))
altura = float(input("ingrese la altura en centimetros (cm) \n"))

imc = peso / ((altura /100) **2)

print(f'resultado imc es: {imc:.2f} [kg/m2]')

if imc < 18.5:
    clasificacion = "Bajo Peso"

elif imc < 25:
    clasificacion = "Adecuado"

elif imc < 30:
    clasificacion = "Sobrepeso"
    
elif imc < 35:
    clasificacion = "Obesidad Grado I"
    
elif imc < 40:
    clasificacion = "Obesidad Grado II"
    
else:
    clasificacion = "Obesidad Grado III"
    
print(f'clasificacion segun la OMS: {clasificacion}')