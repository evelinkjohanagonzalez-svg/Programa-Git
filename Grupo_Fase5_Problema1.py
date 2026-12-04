# Curso: Fundamentos de Programacion (213022)
# Fase 5 - Evaluacion Final POA
# Problema 1: Evaluacion del nivel de compromiso de sesiones de clientes


def clasificar_compromiso(duracion, clics):
    """Calcula el nivel de compromiso de una sesion segun su duracion y clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Recorre la matriz de sesiones e imprime el reporte de compromiso por cliente."""
    print("=" * 45)
    print("   INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 45)
    print(f"{'ID Cliente':<15} | {'Nivel de Compromiso':<20}")
    print("-" * 45)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {nivel:<20}")

    print("=" * 45)


def main():
    # Matriz inicial: [ID del Cliente, Duracion (segundos), Numero de clics]
    sesiones = [
        ["CLI-101", 240, 12],
        ["CLI-102", 45, 5],
        ["CLI-103", 120, 6],
        ["CLI-104", 300, 2],
        ["CLI-105", 185, 9],
        ["CLI-106", 90, 4],
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()
