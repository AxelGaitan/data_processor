from __future__ import annotations

from input_utils import ask_non_empty_string, ask_int_min, ask_float_min
from stats import summary


def main() -> None:
    print("=== Registro semanal docente ===")

    nombre_docente = ask_non_empty_string("Nombre del docente: ")
    cantidad_clases = ask_int_min("Cantidad de clases en la semana: ", min_value=0)

    duraciones: list[float] = []
    clase_actual = 1
    while clase_actual <= cantidad_clases:
        duracion = ask_float_min(
            f"Duración en horas de la clase {clase_actual}: ",
            min_value=0.0,
            strict=True,  # estricta: debe ser > 0
        )
        duraciones.append(duracion)
        clase_actual += 1

    s = summary(duraciones)

    print("\n--- Resumen ---")
    print("Docente:", nombre_docente)
    print("Clases registradas:", cantidad_clases)
    print("Total de horas:", s["total"])
    print("Promedio por clase:", s["average"])
    print("Máximo:", s["max"])
    print("Mínimo:", s["min"])

    if s["total"] > 10:
        print("Estado: carga alta. Recomendación: revisar descansos y planificación.")
    else:
        print("Estado: carga razonable.")


if __name__ == "__main__":
    main()
