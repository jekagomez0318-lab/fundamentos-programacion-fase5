# Nombre del estudiante: Jessika Gomez Alba
# Grupo: 213022B_2204
# Programa: Ingeniería de Sistemas
# Fase 5: Evaluacion Final POA
# Código Fuente: Autoría propia
# Descripción: Solución del Problema 5 - Cálculo de horas semanales y clasificación de jornada laboral utilizando matrices.

UMBRAL_HORAS_SEMANALES = 40.0

def calcular_y_clasificar_jornada(recurso_fila: list) -> tuple[str, float, str]:
    """
    Recibe una fila con [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes].
    Calcula el total de horas semanales y clasifica la jornada laboral.
    """
    nombre = str(recurso_fila[0]).strip()
    horas_dias = recurso_fila[1:6]

    if len(horas_dias) != 5:
        raise ValueError(f"El recurso '{nombre}' debe tener exactamente 5 registros diarios (Lunes a Viernes).")

    total_horas = 0.0
    for horas in horas_dias:
        if not isinstance(horas, (int, float)) or isinstance(horas, bool):
            raise ValueError(f"Valor de horas inválido para '{nombre}': {horas}")
        if horas < 0:
            raise ValueError(f"Las horas no pueden ser negativas para '{nombre}': {horas}")
        total_horas += float(horas)

    if total_horas > UMBRAL_HORAS_SEMANALES:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def mostrar_reporte_jornadas(matriz_recursos: list[list]) -> None:
    """
    Recorre la matriz de recursos, invoca la función de cálculo/clasificación
    y muestra el informe final en consola.
    """
    print("=" * 65)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    print("=" * 65)

    for fila in matriz_recursos:
        nombre, total_horas, clasificacion = calcular_y_clasificar_jornada(fila)
        print(
            f"Recurso: {nombre:<20} | "
            f"Total horas: {total_horas:>5.1f} h | "
            f"Jornada: {clasificacion}"
        )

    print("=" * 65)


def main() -> None:
    # Matriz de 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_equipo = [
        ["Camila Rojas", 8, 8, 8, 8, 8],          # 40.0 h -> Horario estándar
        ["Andrés Molina", 9, 8.5, 9, 8, 8.5],    # 43.0 h -> Sobretiempo
        ["Valeria Torres", 7.5, 8, 7, 8, 7.5],   # 38.0 h -> Horario estándar
        ["Diego Herrera", 10, 8, 8.5, 9, 7],     # 42.5 h -> Sobretiempo
    ]

    mostrar_reporte_jornadas(matriz_equipo)


if __name__ == "__main__":
    main()