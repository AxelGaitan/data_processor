def pedir_nombre():
    nombre=input("Nombre del docente: ").strip()
    return nombre
def pedir_entero(mensaje):
    valor = int(input(mensaje))
    return valor
def pedir_flotante(mensaje):
    valor= float (input(mensaje))
    return valor
def main():
    print("=== Registro semanal docente ===")



    nombre= pedir_nombre()
    if nombre == "":
        print("Error: el nombre no debe estar vacío.")
        return
    

    cantidad=pedir_entero("Cantidad de clases en la semana: ")
    if cantidad < 0:
        print("Error: la cantidad de clases no puede ser negativa.")
        return

    total_horas=0.0
    clase_actual= 1

    while clase_actual <= cantidad:
        duracion = pedir_flotante(f"Duracion en horas de la clase {clase_actual}: ")
        if duracion <=0:
            print("Error: la duracion debe ser mayor que 0.")
            return
        total_horas = total_horas + duracion
        clase_actual = clase_actual + 1
    
    print ("---Resumen---"  )
    print("Docente:", nombre)
    print("Clases registradas:", cantidad)
    print("Total de horas:",total_horas)

    if total_horas > 10:
        print("Estado: carga alta. Recomendación: revisar descansos y planificacion.")
    else:
        print("Estado: carga razonable.")


if __name__ == "__main__":
    main()