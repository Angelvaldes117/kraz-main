# utils.py

import copy

def resolver_hungaro(matriz):
    n = len(matriz)
    matriz_original = copy.deepcopy(matriz)

    filas_etiquetas = [f"Empleado {i+1}" for i in range(n)]
    columnas_etiquetas = [f"Tarea {j+1}" for j in range(n)]

    minimos_por_fila = [min(fila) for fila in matriz]

    pasos = []

    # Paso 1: Reducción por filas
    matriz_reducida = [list(fila) for fila in matriz]
    for i in range(n):
        min_fila = min(matriz_reducida[i])
        matriz_reducida[i] = [x - min_fila for x in matriz_reducida[i]]
    pasos.append({
        "matriz": copy.deepcopy(matriz_reducida),
        "matriz_asignada": [[False]*n for _ in range(n)],
        "filas": filas_etiquetas,
        "columnas": columnas_etiquetas,
        "titulo": "Paso 1: Reducción por filas"
    })

    # Paso 2: Reducción por columnas
    for j in range(n):
        col = [matriz_reducida[i][j] for i in range(n)]
        min_col = min(col)
        for i in range(n):
            matriz_reducida[i][j] -= min_col
    pasos.append({
        "matriz": copy.deepcopy(matriz_reducida),
        "matriz_asignada": [[False]*n for _ in range(n)],
        "filas": filas_etiquetas,
        "columnas": columnas_etiquetas,
        "titulo": "Paso 2: Reducción por columnas"
    })

    # Paso 3: Asignación de ceros (greedy simple)
    asignacion_final = []
    filas_usadas = set()
    cols_usadas = set()
    for i in range(n):
        for j in range(n):
            if matriz_reducida[i][j] == 0 and i not in filas_usadas and j not in cols_usadas:
                asignacion_final.append((i, j))
                filas_usadas.add(i)
                cols_usadas.add(j)

    matriz_asignada = [[False] * n for _ in range(n)]
    for i, j in asignacion_final:
        matriz_asignada[i][j] = True

    pasos.append({
        "matriz": copy.deepcopy(matriz_reducida),
        "matriz_asignada": matriz_asignada,
        "filas": filas_etiquetas,
        "columnas": columnas_etiquetas,
        "titulo": "Paso 3: Asignación de ceros",  # ← Cambiado el título
    })

    costo_total = sum(matriz_original[i][j] for i, j in asignacion_final)

    return {
        "matriz_costos": matriz_original,
        "asignacion_final": asignacion_final,
        "pasos": pasos,
        "costo_total": costo_total,
        "filas_etiquetas": filas_etiquetas,
        "columnas_etiquetas": columnas_etiquetas,
        "minimos_por_fila": minimos_por_fila,
    }