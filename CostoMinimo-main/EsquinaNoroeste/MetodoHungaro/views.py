# views.py

from django.shortcuts import render
from .forms import MatrixForm
from .utils import resolver_hungaro

def hungaro(request):
    if request.method == "POST":
        step = request.POST.get("step")

        # En views.py, Paso 1:
        if step == "1":
            form = MatrixForm(request.POST)
            if form.is_valid():
                n = form.cleaned_data["n"]  # ← Solo un campo
                indices = list(range(n))
                return render(
                    request,
                    "MetodoHungaro/hungaro_step2.html",
                    {"step": 2, "n": n, "indices": indices},
                )
            else:
                return render(
                    request,
                    "MetodoHungaro/hungaro.html",
                    {"form": form, "step": 1},
                )

        elif step == "2":
            n = int(request.POST.get("n"))
            matriz_costos = []
            for i in range(n):
                fila = request.POST.getlist(f"costo_{i}[]")
                fila = [int(x) if x.strip() != '' else 0 for x in fila[:n]]
                while len(fila) < n:
                    fila.append(0)
                matriz_costos.append(fila)

            resultado = resolver_hungaro(matriz_costos)

            # === Preparar datos para el template SIN custom_filters ===
            # Tabla original con mínimos por fila
            tabla_original = []
            for i, fila_etiqueta in enumerate(resultado['filas_etiquetas']):
                celdas = []
                for j, col_etiqueta in enumerate(resultado['columnas_etiquetas']):
                    valor = resultado['matriz_costos'][i][j]
                    es_minimo = valor == resultado['minimos_por_fila'][i]
                    celdas.append({
                        'valor': valor,
                        'es_minimo': es_minimo
                    })
                tabla_original.append({
                    'etiqueta': fila_etiqueta,
                    'celdas': celdas
                })

            # Pasos procesados
            pasos_procesados = []
            for paso in resultado['pasos']:
                filas_datos = []
                for i, fila_etiqueta in enumerate(paso['filas']):
                    celdas_fila = []
                    for j, col_etiqueta in enumerate(paso['columnas']):
                        valor = paso['matriz'][i][j]
                        asignada = paso.get('matriz_asignada', [[False]*n for _ in range(n)])[i][j]
                        linea_vertical = paso.get('cols_con_linea', []) and j in paso['cols_con_linea']
                        celdas_fila.append({
                            'valor': valor,
                            'asignada': asignada,
                            'linea_vertical': linea_vertical
                        })
                    linea_horizontal = paso.get('filas_con_linea', []) and i in paso['filas_con_linea']
                    filas_datos.append({
                        'etiqueta': fila_etiqueta,
                        'celdas': celdas_fila,
                        'linea_horizontal': linea_horizontal
                    })
                pasos_procesados.append({
                    'titulo': paso['titulo'],
                    'columnas': paso['columnas'],
                    'filas': filas_datos,
                    'cols_con_linea': paso.get('cols_con_linea', []),
                })

            return render(
                request,
                "MetodoHungaro/hungaro_result.html",
                {
                    "resultado": resultado,
                    "tabla_original": tabla_original,
                    "pasos_procesados": pasos_procesados,
                    "columnas_etiquetas": resultado['columnas_etiquetas'],
                },
            )

    else:
        form = MatrixForm()
        return render(
            request,
            "MetodoHungaro/hungaro.html",
            {"form": form, "step": 1},
        )