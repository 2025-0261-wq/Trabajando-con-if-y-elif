#Pide la hora (0-23) y determina si es "Mañana" (6-11), "Tarde" (12-17), "Noche"
# (18-23) o "Madrugada" (0-5).

print("Ingrese la hora (0-23):")
hora = int(input())
if 6 <= hora <= 11:
    periodo = "Mañana"
elif 12 <= hora <= 17:
    periodo = "Tarde"
elif 18 <= hora <= 23:
    periodo = "Noche"
elif 0 <= hora <= 5:
    periodo = "Madrugada"
else:
    periodo = "Hora inválida"
print(f"El periodo del día es: {periodo}")
