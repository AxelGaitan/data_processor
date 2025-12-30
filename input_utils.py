from __future__ import annotations


def ask_non_empty_string(prompt: str) -> str:
    value = ""
    while value.strip() == "":
        value = input(prompt).strip()
        if value == "":
            print("Error: el valor no puede estar vacío.")
    return value


def ask_int_min(prompt: str, min_value: int = 0) -> int:
    value = min_value - 1
    while value < min_value:
        try:
            value = int(input(prompt))
            if value < min_value:
                print(f"Error: ingrese un entero >= {min_value}.")
        except ValueError:
            print("Error: ingrese un número entero válido.")
    return value


def ask_float_min(prompt: str, min_value: float = 0.0, strict: bool = True) -> float:
    value = min_value
    invalid = True
    while invalid:
        try:
            value = float(input(prompt))
            if strict:
                invalid = value <= min_value
                if invalid:
                    print(f"Error: ingrese un número > {min_value}.")
            else:
                invalid = value < min_value
                if invalid:
                    print(f"Error: ingrese un número >= {min_value}.")
        except ValueError:
            print("Error: ingrese un número válido (por ejemplo 1.5).")
    return value
