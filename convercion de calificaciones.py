#Solicita la calificación numérica de un estudiante (0-100) y conviértela en una letra:
#  90-100: A
# 80-89: B 
# 70-79: C
# 60-69: D 
# 0-59: F

print("Ingrese la calificación numérica (0-100):")
calificacion = int(input())
if 90 <= calificacion <= 100:
    letra = 'A'
elif 80 <= calificacion < 90:
    letra = 'B'
elif 70 <= calificacion < 80:
    letra = 'C'
elif 60 <= calificacion < 70:
    letra = 'D'
elif 0 <= calificacion < 60:
    letra = 'F'
else:
    letra = 'Calificación inválida'
print(f"La calificación en letra es: {letra}")
