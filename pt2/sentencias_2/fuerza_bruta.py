from string import ascii_lowercase
import getpass

password = getpass.getpass("Escribe contraseña: ")

def fuerza_bruta(password):
    intentos = 0
    encontrada = ""
    
    for letra_objetivo in password:
        for letra in ascii_lowercase:
            intentos += 1
            if letra == letra_objetivo:
                encontrada += letra
                break  
    return intentos, encontrada


intentos, resultado = fuerza_bruta(password)
print(f"Contraseña encontrada: {resultado}")
print(f"Número total de intentos: {intentos}")
