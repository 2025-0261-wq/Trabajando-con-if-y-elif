#Solicita el peso (kg) y la altura (m) de una persona, calcula su Índice de Masa
#Corporal (IMC = peso / altura²) y clasifícalo:
#  <18.5: Bajo peso
#  18.5-24.9: Normal
# 25-29.9: Sobrepeso
# 30 o más: Obesidad

print("Ingrese su peso en kg:")
peso = float(input())
print("Ingrese su altura en metros:")
altura = float(input())
imc = peso / (altura ** 2)
if imc < 18.5:
    clasificacion = "Bajo peso"
elif 18.5 <= imc <= 24.9:
    clasificacion = "Normal"
elif 25 <= imc <= 29.9:
    clasificacion = "Sobrepeso"
else:
    clasificacion = "Obesidad"
print(f"Su IMC es: {imc:.2f}, Clasificación: {clasificacion}")