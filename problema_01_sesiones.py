# Problema 1: Evaluación de nivel de compromiso en sesiones de clientes
# Curso: Fundamentos de Programación - UNAD
# Formato por fila: [ID del Cliente, Duración de la sesión (en segundos), Número de clics]

SESIONES_CLIENTES = [
    ["CLI-01", 240, 12],  # Duración > 180 y clics > 8 -> "Alto"
    ["CLI-02", 45, 6],    # Duración < 60 -> "Bajo"
    ["CLI-03", 150, 2],   # Clics < 3 -> "Bajo"
    ["CLI-04", 120, 5],   # No cumple Alto ni Bajo -> "Medio"
    ["CLI-05", 180, 9],   # Duración no supera 180 -> "Medio"
    ["CLI-06", 300, 10],  # Duración > 180 y clics > 8 -> "Alto"
]


def clasificar_compromiso(duracion_seg, num_clics):
    """Clasifica el compromiso de una sesión según duración (seg) y número de clics."""
    if duracion_seg > 180 and num_clics > 8:
        return "Alto"
    elif duracion_seg < 60 or num_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def evaluar_sesiones(matriz_sesiones):
    """Recorre la matriz de sesiones y retorna una lista de tuplas (id_cliente, nivel)."""
    informe = []
    for fila in matriz_sesiones:
        id_cliente = fila[0]
        duracion_seg = fila[1]
        num_clics = fila[2]
        nivel = clasificar_compromiso(duracion_seg, num_clics)
        informe.append((id_cliente, nivel))
    return informe


def mostrar_informe(informe):
    """Imprime el informe final con el ID del cliente y su clasificación de compromiso."""
    print("=== INFORME DE COMPROMISO POR SESIÓN ===")
    for id_cliente, nivel in informe:
        print(f"ID del cliente: {id_cliente} | Nivel de compromiso: {nivel}")


def main():
    """Función principal que ejecuta la evaluación estructurada."""
    if len(SESIONES_CLIENTES) < 5:
        print("Advertencia: la matriz debe tener al menos 5 sesiones.")
        return

    informe_final = evaluar_sesiones(SESIONES_CLIENTES)
    mostrar_informe(informe_final)


if __name__ == "__main__":
    main()