# ==============================================================================
# UNAD - Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 5: Cálculo de horas trabajadas y clasificación de jornada laboral
# ==============================================================================

def clasificar_jornada(total_horas):
    """
    Función que recibe el total de horas semanales de un recurso
    y retorna la clasificación según la regla de negocio.
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_equipo(matriz_equipo):
    """
    Función principal de procesamiento que recorre la matriz,
    calcula la suma de horas de cada persona y muestra el informe final.
    """
    print("=" * 65)
    print("        INFORME DE JORNADA LABORAL Y HORAS SEMANALES")
    print("=" * 65)
    print(f"{'Nombre':<20} | {'Total Horas':<15} | {'Clasificación':<20}")
    print("-" * 65)

    # Recorremos la matriz fila por fila usando un ciclo for
    for recurso in matriz_equipo:
        nombre = recurso[0]
        # Extraemos las horas de Lunes a Viernes (posiciones 1 a 5) y las sumamos
        horas_semana = recurso[1:]
        total_horas = sum(horas_semana)

        # Invocamos la función de clasificación
        clasificacion = clasificar_jornada(total_horas)

        # Mostramos los resultados formateados
        print(f"{nombre:<20} | {total_horas:<15.1f} | {clasificacion:<20}")

    print("=" * 65)


# --- PROGRAMA PRINCIPAL ---
if __name__ == "__main__":
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo_trabajo = [
        ["Sebastian Sarmiento", 8.0, 9.0, 8.5, 8.0, 9.0],      # Suma: 42.5 h -> Sobretiempo
        ["Alberto Casallas", 8.0, 8.0, 7.5, 8.0, 8.0],         # Suma: 39.5 h -> Horario estándar
        ["Lina Rojas", 9.0, 9.5, 9.0, 8.5, 9.0],    # Suma: 45.0 h -> Sobretiempo
        ["Veronica Sanabria", 7.5, 8.0, 8.0, 8.0, 7.5]        # Suma: 39.0 h -> Horario estándar
    ]

    # Ejecución de la solución
    procesar_equipo(equipo_trabajo)
