# RETO 2: CONTROL DE INVENTARIO
# Corrige los errores para registrar una venta y actualizar las existencias.

print("===== CONTROL DE INVENTARIO =====")

producto = input("Nombre del producto: ")
existencias = int(input("Existencias actuales: "))
venta = int(input("Cantidad a vender: "))

if venta <= 0:
    print("Cantidad de venta inválida")

elif venta > existencias:
    print("No hay suficientes productos")

else:
    existencias = existencias - venta
    print("Venta realizada correctamente")

if existencias <= 5:
    print("ALERTA: Es necesario reabastecer")

print("Producto:", producto)
print("Existencias restantes:", existencias)
