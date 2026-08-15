Preciosuscripcion = int(input("Ingrese precio suscripcion: \n"))
numerousuariosn = int(input("Ingrese el numero de usuarios normales: \n"))
numerousuariosp = int(input("Ingrese el numero de usuarios premium: \n"))
gastototal = int(input("Ingrese el gasto total: \n"))
porcentaje = 1.5

utilidades =  (Preciosuscripcion * numerousuariosn) + ((Preciosuscripcion * porcentaje) * numerousuariosp) - gastototal

print(f'Utilidades: {int(utilidades)}')