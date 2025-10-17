#Solicita la calificación de un estudiante (0-100),
#  y determina si aprobó (mínimo 60) o reprobó

print("Ingresa tu calificacion (0-100):")
calificacion = int(input())
if calificacion < 0 or calificacion > 100:
    print("Calificación no válida") 
elif calificacion >= 60:
    print("Aprobaste")
else:   
    print("Reprobaste")
    