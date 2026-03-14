# Definir las calificaciones de cada estudiante (por ejemplo, 3 materias cada uno)
estudiante1 = {"nombre": "Ana", "calificaciones": [8.5, 9.0, 7.8]}
estudiante2 = {"nombre": "Luis", "calificaciones": [6.2, 7.5, 8.0]}
estudiante3 = {"nombre": "Marta", "calificaciones": [9.2, 8.8, 9.5]}

# Función para calcular el promedio de un estudiante
def promedio_estudiante(estudiante):
    suma = sum(estudiante["calificaciones"])
    cantidad = len(estudiante["calificaciones"])
    return suma / cantidad

# Calcular y mostrar resultados
prom_ana = promedio_estudiante(estudiante1)
prom_luis = promedio_estudiante(estudiante2)
prom_marta = promedio_estudiante(estudiante3)

print(f"Promedio de {estudiante1['nombre']}: {prom_ana:.2f}")
print(f"Promedio de {estudiante2['nombre']}: {prom_luis:.2f}")
print(f"Promedio de {estudiante3['nombre']}: {prom_marta:.2f}")

# También podemos calcular el promedio general de todos los estudiantes
promedio_general = (prom_ana + prom_luis + prom_marta) / 3
print(f"\nPromedio general de los tres estudiantes: {promedio_general:.2f}")
