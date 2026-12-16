from services.servicemascotas import ServiceMascotas
print("Probando servicio de mascota")
service = ServiceMascotas()
respuesta = service.saludando()
print(respuesta)
mascota = service.getMascota()
lista = service.getMuchasMascotas()
for mascota in lista:
    print(f"{mascota.nombre} - {mascota.raza}")
print("Fin del programa")