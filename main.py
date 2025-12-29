def pedir_nombre():
        nombre=input("Nombre del docente: ").strip()
        return nombre
    
def pedir_entero(mensaje):
    valor=-1
    while valor<=0:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Debe ingresar un número valido.")
    return valor
        
        
            
def pedir_flotante(mensaje):
    valor=-1
    while valor<=0:
        try:
            valor= float(input(mensaje))
        except ValueError:
            print("Debe ingresar un número valido.")
    return valor


def main():
    print("=== Registro semanal docente ===")


    nombre= pedir_nombre()
    if nombre == "":
        print("Error: el nombre no debe estar vacío.")
        return
    

    cantidad = pedir_entero("Cantidad de clases en la semana: ")
    if cantidad is None:
        return
    if cantidad < 0:
        print("Error: la cantidad de clases no puede ser negativa.")
        return

    total_horas=0.0
    clase_actual= 1

    while clase_actual <= cantidad:
        duracion = pedir_flotante(f"Duración en horas de la clase {clase_actual}: ")
        if duracion is None:
            return
        if duracion <= 0:
            print("Error: la duración debe ser mayor que 0.")
            return
            
        total_horas = total_horas + duracion
        clase_actual = clase_actual + 1
    
    print ("\n--- Resumen ---"  )
    print("Docente:", nombre)
    print("Clases registradas:", cantidad)
    print("Total de horas:",total_horas)

    if total_horas > 10:
        print("Estado: carga alta. Recomendación: revisar descansos y planificacion.")
    else:
        print("Estado: carga razonable.")


if __name__ == "__main__":
    main()
