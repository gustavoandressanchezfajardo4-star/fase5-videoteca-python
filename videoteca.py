"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 4: Videoteca digital

Objetivo:
    Contar cuántos títulos del catálogo cumplen simultáneamente:
        - Calificación mayor o igual a un umbral definido, y
        - Año de lanzamiento mayor o igual a un año límite establecido.
"""

# ----------------------------------------------------------------------
# DATOS INICIALES
# Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
# ----------------------------------------------------------------------
catalogo = [
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["Parásitos", 2019, 8.5, "Drama"],
    ["El Padrino", 1972, 9.2, "Crimen"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Oppenheimer", 2023, 8.3, "Biografía"],
    ["Cats", 2019, 3.5, "Musical"],
    ["Matrix", 1999, 8.7, "Acción"],
    ["Duna", 2021, 8.0, "Ciencia ficción"],
]

# Criterios (se pueden cambiar para probar otros casos)
UMBRAL_CALIFICACION = 8.0
ANIO_LIMITE = 2010


# ----------------------------------------------------------------------
# MÓDULO (FUNCIÓN)
# ----------------------------------------------------------------------
def contar_titulos(matriz, umbral, anio_limite):
    """
    Recorre la matriz y cuenta los títulos que cumplen ambos criterios.

    Parámetros:
        matriz       -- lista de filas [titulo, anio, calificacion, genero]
        umbral       -- calificación mínima requerida
        anio_limite  -- año de lanzamiento mínimo requerido

    Retorna:
        cantidad (int) de títulos que cumplen los dos criterios a la vez.
    """
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        if calificacion >= umbral and anio >= anio_limite:
            contador += 1
    return contador


# ----------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------------------
def main():
    print("=== VIDEOTECA DIGITAL ===")
    print(f"Criterios: calificación >= {UMBRAL_CALIFICACION} "
          f"y año >= {ANIO_LIMITE}\n")

    print("Catálogo evaluado:")
    for fila in catalogo:
        cumple = fila[2] >= UMBRAL_CALIFICACION and fila[1] >= ANIO_LIMITE
        marca = "SÍ cumple" if cumple else "no cumple"
        print(f"  - {fila[0]} ({fila[1]}, {fila[2]}, {fila[3]}): {marca}")

    total = contar_titulos(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)

    print(f"\nTotal de títulos que cumplen ambos criterios: {total}")


if __name__ == "__main__":
    main()
