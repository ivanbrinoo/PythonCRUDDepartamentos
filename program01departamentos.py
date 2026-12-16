from services.servicedepartamentos import ServiceDepartamentos
print("CRUD Departamentos")
service = ServiceDepartamentos()
print("1.- Insertar departamento")
print("2.- Eliminar departamento")
print("3.- Modificar departamento")
print("4.- Buscar departamento")
print("5.- Mostrar todos los departamentos")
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
elif opcion == 4:
    id = int(input("Introduce el ID a buscar:"))
    departamento = service.buscarDepartamento(id)
    print(f"{departamento.numero} - {departamento.nombre} - {departamento.localidad}")
elif opcion == 5:
    lista = service.mostrarTodosDepartamentos()
    for departamento in lista:
        print(f"{departamento.numero} - {departamento.nombre} - {departamento.localidad}")
print("Fin del programa")