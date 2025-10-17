# Solicita al usuario el valor de un ángulo en grados y 
# determina si es agudo (<90°), recto (90°), obtuso (>90° y <180°) o llano (180°).

print("Ingrese el valor del ángulo en grados:")
angulo = float(input()) 
if angulo < 0 or angulo > 180:
    print("Valor de ángulo no válido")
elif angulo < 90:
    print("El ángulo es agudo.")
elif angulo == 90:
    print("El ángulo es recto.")
elif angulo < 180:
    print("El ángulo es obtuso.")
else:
    print("El ángulo es llano.")
    
