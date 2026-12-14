print("Introduce los datos del nuevo empleado")
while(True):
    try:
        numeroEmpleado=int(input("Introduce el numero de empleado"))
        if numeroEmpleado<0:
            raise ValueError
        apellido=str(input("Introduce el apellido del empleado"))
        if apellido=="":
            print("El campo no puede estar vacio")
        puesto=str(input("Introduce el puesto del empleado"))
        if puesto=="":
            print("El campo no puede estar vacio")
        dpartNum=int(input("Introduce el numero de departamento"))
        if dpartNum<0:
            raise ValueError
        salario=float(input("Introduce el salario del empleado"))
        if salario<0:
            raise ValueError
        break
    except ValueError:
        print("El valor introducido no es valido")