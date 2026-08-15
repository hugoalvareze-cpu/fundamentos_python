Preciosuscripcion = int(input("Ingrese precio suscripcion: \n"))
numerousuarios = int(input("Ingrese el numero de usuarios: \n"))
gastototal = int(input("Ingrese el gasto total: \n"))


utilidades =  (Preciosuscripcion * numerousuarios) - gastototal

print(f'Utilidades: {int(utilidades)}')