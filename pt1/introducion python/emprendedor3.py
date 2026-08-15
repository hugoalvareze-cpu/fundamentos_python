Preciosuscripcion = int(input("Ingrese precio suscripcion: \n"))
numerousuariosn = int(input("Ingrese el numero de usuarios normales: \n"))
numerousuariosp = int(input("Ingrese el numero de usuarios premium: \n"))
gastototal = int(input("Ingrese el gasto total: \n"))
porcentaje = 1.5

utilidadesact =  (Preciosuscripcion * numerousuariosn) + ((Preciosuscripcion * porcentaje) * numerousuariosp) - gastototal

print(f'Utilidades actuales: {int(utilidadesact)}')

utilidesanterior = int(input("utilidaes del año anterior: \n"))

razon = utilidadesact / utilidesanterior

print(f'razon: {(razon): .2f}')