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
    valor=-1.0
    while valor<=0:
        try:
            valor= float(input(mensaje))
            if valor<= 0:
                print("Debe ingresar un número mayor que 0.")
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
    
    duraciones= []
    clase_actual= 1
    



    total_horas=0.0
    clase_actual= 1
    duraciones=[]
    
    
    while clase_actual <= cantidad:
        duracion = pedir_flotante(f"Duración en horas de la clase {clase_actual}: ")
        duraciones.append(duracion)    
        clase_actual=clase_actual+1
    
    
    #total de las horas:
    total_horas= 0.0
    i= 0
    while i < len(duraciones):
        total_horas = total_horas + duraciones[i]
        i = i + 1
    
    
    #promedio:
    if cantidad >0:
        promedio = total_horas / cantidad
    else:
        promedio = 0.0
        
    #por ultimo el maximo y minimo.
    if cantidad > 0:
        maximo = duraciones[0]
        minimo = duraciones[0]
        
        i = i
        while i < len(duraciones):
            v= duraciones [i]
            if v > maximo:
                maximo=v
            if v < minimo:
                minimo= v
            i=i+1
    else:
            maximo = 0.0
            minimo=0.0
        
    print ("\n--- Resumen ---"  )
    print("Docente:",nombre)
    print("Clases registradas:",cantidad)
    print("Total de horas:",total_horas)
    print("Promedio:",promedio)
    print("el máximo de tiempo:",maximo)
    print("El mínimo de tiempo:",minimo)
    if total_horas > 10:
        print("Estado: carga alta. Recomendación: revisar descansos y planificacion.")
    else:
        print("Estado: carga razonable.")


if __name__ == "__main__":
    main()
