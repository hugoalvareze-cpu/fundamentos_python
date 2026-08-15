import pprint
from datetime import datetime

recordatorios = [['2021-01-01', "11:00", "Levantarse y ejercitar"],
 ['2021-05-01', "15:00", "No trabajar"],
 ['2021-07-15', "13:00", "No hacer nada es feriado"],
 ['2021-09-18', "16:00", "Ramadas"],
 ['2021-12-25', "00:00", "Navidad"]]

print(f"{recordatorios}\n")

recordatorios.append(['2021-02-02', '06:00', 'Empezar el Año'])

print(f"{recordatorios}\n")

for recordatorio in recordatorios:
    if recordatorio [0] == '2021-07-15':
        recordatorio [0] = '2021-07-16'

print(f"{recordatorios}\n")

for recordatorio in recordatorios:
    if recordatorio [2] == 'No trabajar':
        recordatorios.remove(recordatorio)
        
print(f"{recordatorios}\n")

recordatorios.append(['2021-12-24', '22:00', "Cena de Navidad"])
recordatorios.append(['2021-12-31', '22:00', "Cena de Año Nuevo"])

print(f"{recordatorios}\n")

recordatorios.sort(key=lambda x: datetime.strptime(x[0], "%Y-%m-%d"))

pprint.pprint(recordatorios)