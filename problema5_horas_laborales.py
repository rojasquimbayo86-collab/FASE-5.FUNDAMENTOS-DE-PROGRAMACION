# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 5: Control de horas laborales

# Matriz: nombre del recurso y horas trabajadas de lunes a viernes.
trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 8, 9, 8, 8, 9],
    ["Pedro", 7, 8, 8, 8, 7],
    ["Laura", 9, 9, 9, 9, 9]
]


def calcular_horas(registro):
    """Calcula la suma de horas trabajadas de lunes a viernes."""
    total = 0
    for i in range(1, 6):
        total = total + registro[i]
    return total


def clasificar_jornada(total):
    """Clasifica la jornada segun el total semanal."""
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra el reporte de cada trabajador."""
    print("=" * 58)
    print("       REPORTE SEMANAL DE HORAS LABORALES")
    print("=" * 58)
    print("{:<15} {:>12} {:>25}".format(
        "Trabajador", "Total horas", "Clasificacion"))
    print("-" * 58)

    for trabajador in matriz:
        nombre = trabajador[0]
        total = calcular_horas(trabajador)
        jornada = clasificar_jornada(total)

        print("{:<15} {:>12} {:>25}".format(
            nombre, total, jornada))

    print("=" * 58)


# Programa principal
if __name__ == "__main__":
    mostrar_reporte(trabajadores)
