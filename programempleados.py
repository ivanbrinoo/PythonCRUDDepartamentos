from services.serviceempleados import ServiceEmpleados

print("Program empleados Oracle")
service = ServiceEmpleados()
print("1.- Todos los empleados")
print("2.- Buscar empleado")
print("3.- Buscar empleados por departamento")
print("4.- Modificar salario de los empleados por Oficio")
print("5.- Mostrar empleados por oficio")
print("Seleccione una opcion: ")
opcion = int(input())

if opcion == 1:
    lista = service.mostrarEmpleados()
    for emp in lista:
        print(f"{emp.idempleado} // {emp.apellido} // {emp.oficio} // {emp.salario} // {emp.departamento}")

elif opcion == 2:
    id = int(input("Ingrese el id a buscar: "))
    emp = service.buscarEmpleado(id)
    print(f"{emp.idempleado} // {emp.apellido} // {emp.oficio} // {emp.salario} // {emp.departamento}")

elif opcion == 3:
    id = int(input("Ingrese el id a buscar: "))
    lista = service.getEmpleadosDepartamento(id)
    for emp in lista:
        print(f"{emp.idempleado} // {emp.apellido} // {emp.oficio} // {emp.salario} // {emp.departamento}")

elif opcion == 4:
    oficio = input("Ingrese el oficio: ")
    incremento = int(input("Ingrese el incremento: "))
    modificados = service.incrementarSalario(oficio, incremento)
    print(f"Empleados modificados: {modificados}")

elif opcion == 5:
    oficio = input("Ingrese el oficio a buscar: ")
    lista = service.getEmpleadosOficio(oficio)
    for emp in lista:
        print(f"{emp.idempleado} // {emp.apellido} // {emp.oficio} // {emp.salario} // {emp.departamento}")

print("Fin de programa")