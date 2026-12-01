# ============================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Código del curso: 213022
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital
# Estudiante: Duban Rafael Baldovino Pérez
# Grupo: [Completar grupo]
# Programa: Ingeniería de Sistemas
# Centro: [Completar centro]
# ============================================================


# Función para contar los títulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, anio_limite):

    contador = 0

    for titulo, anio, calificacion, genero in matriz:

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Función principal
def main():

    # Matriz de la videoteca digital
    videoteca = [
        ["Interstellar", 2014, 9.0, "Ciencia ficción"],
        ["Oppenheimer", 2023, 8.5, "Drama"],
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia ficción"],
        ["The Batman", 2022, 8.0, "Acción"],
        ["Joker", 2019, 8.4, "Drama"],
        ["Barbie", 2023, 7.0, "Comedia"],
        ["Tenet", 2020, 7.5, "Ciencia ficción"]
    ]

    # Criterios de popularidad y actualidad
    calificacion_minima = 8.0
    anio_limite = 2020

    # Llamado a la función
    total = contar_titulos(
        videoteca, calificacion_minima, anio_limite
    )

    # Presentación de los resultados
    print("==========================================")
    print("          VIDEOTECA DIGITAL")
    print("==========================================")
    print("Calificación mínima:", calificacion_minima)
    print("Año límite de lanzamiento:", anio_limite)
    print("Total de títulos registrados:", len(videoteca))
    print("Total de títulos que cumplen los criterios:", total)
    print("==========================================")


# Ejecución del programa
main()