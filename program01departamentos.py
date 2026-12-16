from services.servicedepartamentos import ServiceDepartamentos
print("CRUD Departamentos")
service = ServiceDepartamentos()
print("1.- Insertar Departamento")
print("Seleccione una opcion: ")
opcion = int(input())
if opcion == 1:
    id = int(input("Ingrese la ID: "))
    nom = input("Nombre del departamento: ")
    loc = input("Localidad: ")
    respuesta = service.insertarDepartamento(id, nom, loc)
    print(f"Departamentos insertados: {respuesta}")
print("Fin del programa")