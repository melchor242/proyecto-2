"""
EJERCICIO 2 - Cotizador de envíos internacionales
Objetivo: corregir errores en los patrones y en la lógica de selección.
"""

pais = input("País de destino (USA, CANADA, ESPANA, JAPON): ").upper()
peso = float(input("Peso del paquete en kg: "))

match pais:
    case "USA" | "CANADA":
        tarifa = 120
    case "ESPANA" | "JAPON":
        tarifa = 250
    case _:
        tarifa = 0

if peso <= 0:
    print("El peso debe ser mayor que cero.")
elif tarifa == 0:
    print("No tenemos servicio para ese destino.")
else:
    costo = peso + tarifa
    print(f"Destino: {pais}")
    print(f"Peso: {peso} kg")
    print(f"Total del envío: ${costo:.2f}")
