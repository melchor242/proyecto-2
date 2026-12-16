# RETO 3: SISTEMA DE CALIFICACIONES
# Corrige los errores para validar las calificaciones y calcular el promedio.

print("===== SISTEMA DE CALIFICACIONES =====")

nombre = input("Nombre del estudiante: ")

cal1 = float(input("Primera calificación: "))
cal2 = float(input("Segunda calificación: "))
cal3 = float(input("Tercera calificación: "))

if cal1 < 0 or cal1 > 100:
    print("Calificación inválida")

if cal2 < 0 or cal2 > 100:
    print("Calificación inválida")

if cal3 < 0 or cal3 > 100:
    print("Calificación inválida")


promedio = (cal1 + cal2 + cal3) / 3

if promedio >= 90:
    resultado = "Excelente"
elif promedio >= 80:
    resultado = "Bueno"
elif promedio >= 70:
    resultado = "Regular"
else:
    resultado = "Reprobado"

print("Estudiante:", nombre)
print("Promedio:", promedio)
print("Resultado:", resultado)
