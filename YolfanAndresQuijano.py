# Nombre del estudiante: Yolfan Andrés Quijano Pérez
# Grupo: 213022_450
# Programa: Ingeniería Electrónica
# Código Fuente: autoría propia
#
# Fundamentos de Programación - Fase 5 - Evaluación Final POA
# Problema 5: Horas semanales por recurso y clasificación de la jornada laboral
 
# Constantes del problema
UMBRAL_HORAS = 40          # Más de 40 horas semanales = sobretiempo
DIAS_SEMANA = 5            # Lunes a viernes
 
# Matriz de datos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
EQUIPO = [
    ["Ana",    8, 9, 8, 9, 8],
    ["Luis",   8, 8, 8, 8, 8],
    ["Marta",  7, 8, 6, 8, 7],
    ["Carlos", 10, 9, 9, 8, 8],
]
 
 
def calcular_total_horas(registro):
    """Suma las horas trabajadas de lunes a viernes por un recurso.
 
    Parámetros:
        registro: lista [nombre, lunes, martes, miércoles, jueves, viernes].
 
    Retorna:
        El total de horas semanales (número).
 
    Lanza ValueError si el registro está incompleto o si alguna hora no es
    un número entre 0 y 24.
    """
    if len(registro) != DIAS_SEMANA + 1:
        raise ValueError(f"El registro de {registro[0]} debe tener {DIAS_SEMANA} días.")
 
    total = 0
    for posicion in range(1, DIAS_SEMANA + 1):
        horas = registro[posicion]
        if not isinstance(horas, (int, float)) or horas < 0 or horas > 24:
            raise ValueError(f"Horas inválidas para {registro[0]}: {horas}")
        total += horas
    return total
 
 
def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas semanales.
 
    Retorna "Sobretiempo" si el total es mayor a 40 horas; de lo contrario,
    "Horario estándar".
    """
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    return "Horario estándar"
 
 
def evaluar_recurso(registro):
    """Calcula el total semanal y la clasificación de un recurso.
 
    Retorna una tupla (nombre, total_horas, clasificacion).
    """
    total = calcular_total_horas(registro)
    return registro[0], total, clasificar_jornada(total)
 
 
def main():
    """Recorre la matriz y muestra el reporte de jornada de cada recurso."""
    print("=== REPORTE DE JORNADA LABORAL SEMANAL ===")
    print(f"{'Recurso':<10}{'Total horas':<14}{'Jornada'}")
    print("-" * 40)
 
    for registro in EQUIPO:
        try:
            nombre, total, jornada = evaluar_recurso(registro)
            print(f"{nombre:<10}{total:<14g}{jornada}")
        except ValueError as error:
            print(f"Error en los datos: {error}")
 
 
if __name__ == "__main__":
    main()

