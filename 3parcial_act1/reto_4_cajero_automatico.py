# RETO 4: CAJERO AUTOMÁTICO
# Corrige los errores para permitir consultar el saldo y retirar dinero.

print("===== CAJERO AUTOMÁTICO =====")

pin_correcto = "1234"
saldo = 5000

pin = input("Ingresa tu PIN: ")

if pin == pin_correcto:
    print("Acceso autorizado")

    print("1. Consultar saldo")
    print("2. Retirar dinero")

    opcion = int(input("Selecciona una opción: "))

    if opcion == 1:
        print("Tu saldo es:", saldo)

    elif opcion == 2:
        retiro = float(input("Cantidad a retirar: "))

        if retiro < saldo:
            saldo = saldo - retiro
            print("Retiro exitoso")
            print("Nuevo saldo:", saldo)
        else:
            print("Saldo insuficiente")

    else:
        print("Opción inválida")

else:
    print("PIN incorrecto")
