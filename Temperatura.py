#Solicita la temperatura en grados Celsius, 
# e imprime un mensaje dependiendo del
# valor:
# ○ Menos de 0°C: “Hace mucho frío”
#  Entre 0°C y 20°C: “Clima fresco”
# Entre 21°C y 30°C: “Clima agradable”
#  Más de 30°C: “Hace mucho calor”

print ("Ingrese la temperatura en grados Celsius:")
temp = float(input())
if temp < 0:
    print("Hace mucho frío")
elif temp <= 20:
    print("Clima fresco")
elif temp <= 30:
    print("Clima agradable")
else:
    print("Hace mucho calor")

