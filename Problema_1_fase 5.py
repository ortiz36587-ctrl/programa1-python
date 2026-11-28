# Nombre del estudiante: Nicolas Ortiz M
# Grupo: 213022_635
# Programa: Fundamentos de programación
# Código Fuente: autoría propia
# Fase 5 - Evaluación Final POA - Problema 1: Evaluación de compromiso de sesiones

# Matriz inicial de sesiones:
# Columna 0: ID del Cliente
# Columna 1: Duración de la sesión (en segundos)
# Columna 2: Número de clics
SESIONES_CLIENTES = [
    ["CLI-001", 240, 12],  # Alto: duración > 180 y clics > 8
    ["CLI-002", 45, 5],    # Bajo: duración < 60
    ["CLI-003", 130, 2],   # Bajo: clics < 3
    ["CLI-004", 150, 6],   # Medio: caso intermedio
    ["CLI-005", 180, 8],   # Medio: valores límite (no son estrictamente mayores)
    ["CLI-006", 310, 15]   # Alto: duración > 180 y clics > 8
]

# Constantes para identificar las columnas de la matriz
INDICE_ID = 0
INDICE_DURACION = 1
INDICE_CLICS = 2


def clasificar_compromiso(duracion, clics):
    """
    Calcula la clasificación de compromiso de una sesión según su duración y clics.

    Parámetros:
        duracion (int | float): Duración de la sesión en segundos.
        clics (int): Cantidad de clics realizados durante la sesión.

    Retorna:
        str: Nivel de compromiso ('Alto', 'Bajo' o 'Medio').
    """
    if duracion < 0 or clics < 0:
        raise ValueError("La duración y el número de clics no pueden ser negativos.")

    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones):
    """
    Recorre la matriz de sesiones, evalúa cada registro y muestra en pantalla
    el informe con el ID del cliente y su clasificación final de compromiso.
    """
    if not matriz_sesiones:
        print("No hay sesiones registradas para analizar.")
        return

    print("======================================================")
    print("   INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
    print("======================================================")
    print(f"{'ID del Cliente':<18} | {'Clasificación de Compromiso'}")
    print("------------------------------------------------------")

    try:
        for sesion in matriz_sesiones:
            id_cliente = sesion[INDICE_ID]
            duracion = sesion[INDICE_DURACION]
            clics = sesion[INDICE_CLICS]

            nivel_compromiso = clasificar_compromiso(duracion, clics)
            print(f"{id_cliente:<18} | {nivel_compromiso}")

    except (IndexError, TypeError, ValueError) as error:
        print(f"Error al procesar los datos de la sesión: {error}")

    print("======================================================")


if __name__ == "__main__":
    generar_informe_compromiso(SESIONES_CLIENTES)