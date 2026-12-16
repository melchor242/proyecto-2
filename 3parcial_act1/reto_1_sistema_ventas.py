# RETO 1: SISTEMA DE VENTAS
# Corrige los errores para que el programa calcule el total de una compra.

print("===== SISTEMA DE VENTAS =====")

print(" NOMBRE DEL CLIENTE: ")
cliente = str(input("Nombre del cliente: "))

print(" QUE DESEA COMPRAR? ")
producto = str(input("Nombre del producto: "))

print(" precio del producto?")
precio = float(input("Precio del producto: "))

print(" cantidad que desea comprar?")
cantidad = int(input("Cantidad: "))


subtotal = precio * cantidad

if subtotal >= 3000:
    descuento = subtotal * 0.15
    total = subtotal - descuento 
elif subtotal >= 1500:
    descuento = subtotal * 0.10
    total = subtotal - descuento 
else:
    descuento = 0
    
    total = subtotal
    



print("\n===== TICKET DE COMPRA =====")
print("Cliente:", cliente)
print("Producto:", producto)
print("Precio:", precio)
print("Cantidad:", cantidad)
print("Subtotal:", subtotal)
print("Descuento:", descuento)
print("Total a pagar:", total)

if total >= 3000:
    print("Gracias por su compra. Cliente frecuente")
else:
    print("Gracias por su compra")
