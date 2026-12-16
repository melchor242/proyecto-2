"""
EJERCICIO 1 - Cajero automático
Objetivo: corregir errores de sintaxis y lógica en match-case.
Prueba con las opciones 1, 2, 3 y 4.
"""

saldo = 2500.0

print("""\n=== CAJERO AUTOMÁTICO ===
1. Consultar saldo
2. Depositar
3. Retirar
4. Salir""")

opcion = int(input("Selecciona una opción: "))

match opcion:
    case 1:
        print(f"Tu saldo es: ${saldo:.2f}")

    case 2:
        cantidad = float(input("Cantidad a depositar: "))
        if cantidad > 0:
            saldo += cantidad
            print(f"Depósito realizado. Nuevo saldo: ${saldo:.2f}")
        else:
            print("La cantidad debe ser mayor que cero.")

    case 3:
        cantidad = float(input("Cantidad a retirar: "))
        if cantidad < saldo:
            saldo -= cantidad
            print(f"Retiro realizado. Nuevo saldo: ${saldo:.2f}")
        else:
            print("Fondos insuficientes.")

    case 4:
        print("Gracias por utilizar el cajero.")

    case _:
        print("Opción no válida.")
