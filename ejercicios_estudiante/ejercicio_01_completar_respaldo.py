"""
Ejercicio 1 - Completar nombre de respaldo

Objetivo:
Crear una funcion que genere un nombre de respaldo con fecha y hora.

Instruccion:
Completa la funcion generar_nombre_respaldo.
"""

from datetime import datetime


def generar_nombre_respaldo(nombre_archivo_original: str) -> str:
    """
    Debe retornar un nombre como:
    respaldo_produccion_finca_2026-05-27_143000.csv
    """
    # TODO: separa el nombre base y la extension.
    # TODO: crea una marca de tiempo usando datetime.now().strftime(...).
    # TODO: retorna el nuevo nombre.
    pass


if __name__ == "__main__":
    resultado = generar_nombre_respaldo("produccion_finca.csv")
    print(resultado)
