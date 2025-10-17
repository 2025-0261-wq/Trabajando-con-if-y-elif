#Solicita el precio de un producto y aplica descuentos según el monto:
#  Menos de $50: 
# sin descuento Entre $50 y $100: 
# 5% Más de $100: 10%

print("Ingrese el precio del producto:")
precio = float(input())
if precio < 50:
    descuento = 0
elif 50 <= precio <= 100:
    descuento = 0.05
else:
    descuento = 0.10
precio_final = precio * (1 - descuento)
print(f"El precio final con descuento es: ${precio_final:.2f}")
