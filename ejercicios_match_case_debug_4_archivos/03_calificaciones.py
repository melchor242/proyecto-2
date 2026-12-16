"""
EJERCICIO 3 - Clasificación de calificaciones
Objetivo: corregir errores de sintaxis y de lógica en los casos.
"""

calificacion = float(input("Ingresa una calificación de 0 a 100: "))

if calificacion < 0 or calificacion > 100:
    print("Calificación fuera de rango.")
else:
    match calificacion:
        case calificacion if calificacion >= 90:
            resultado = "Excelente"
        case calificacion if calificacion >= 80:
            resultado = "Bueno"
        case calificacion if calificacion >= 70:
            resultado = "Suficiente"
        case calificacion if calificacion < 70:
            resultado = "reprobado"


    print("Resultado:", resultado)
