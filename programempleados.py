from services.serviceempleados import ServiceEmpleados

print("Program empleados Oracle")
service = ServiceEmpleados()
print("1.- Todos los empleados")
print("Seleccione una opcion: ")
opcion = int(input())
if opcion == 1:
    lista = service.mostrarEmpleados()
    for emp in lista:
        print(f"{emp.idempleado} // {emp.apellido} // {emp.oficio} // {emp.salario} // {emp.departamento}")

print("Fin de programa")