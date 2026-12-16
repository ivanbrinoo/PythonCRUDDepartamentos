from services.servicedepartamentos import ServiceDepartamentos
print("CRUD Departamentos")
service = ServiceDepartamentos()
print("1.- Insertar Departamento")
print("2.- Eliminar Departamento")
print("3.- Modificar Departamento")
print("Seleccione una opcion: ")
opcion = int(input())
if opcion == 1:
    id = int(input("Ingrese la ID: "))
    nom = input("Nombre del departamento: ")
    loc = input("Localidad: ")
    respuesta = service.insertarDepartamento(id, nom, loc)
    print(f"Departamentos insertados: {respuesta}")
elif opcion == 2:
    id = int(input("Ingrese la ID: "))
    respuesta = service.eliminarDepartamento(id)
    print(f"Departamentos eliminados: {respuesta}")
elif opcion == 3:
    id = int(input("Ingrese la ID: "))
    nombre = input("Ingrese el nuevo nombre: ")
    localidad = input("Ingresa la nueva localidad: ")
    respuesta = service.updateDepartamento(id, nombre, localidad)
    print(f"Departamento actualizado {respuesta}")

print("Fin del programa")