Lista_empleados=[]
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar empleado")
    print("2. Buscar empleado")
    print("3. Eliminar empleado")
    print("4. Actualizar estado")
    print("5. Mostrar empleados")
    print("6. Salir")
    print("=====================================")
def seleccion_usuario():
    try:
        opcion=int(input("Ingrese un numero entre 1 y 6"))
    except:
        print("Debe ingresar un numero entero entre 1 y 6")
    else:
        if 0<opcion<7:
            return opcion
        else:
            print("Debe ingresar un numero entre 1 y 6")
def validacion_nombre(nombre):
    return nombre.strip()!=""
def validacion_edad(edad):
    try:
        num=int(edad)
    except:
        return False
    else:
        return num>0
def validacion_salario(salario):
