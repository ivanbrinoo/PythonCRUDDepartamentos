from models.mascota import Mascota

class ServiceMascotas:
    def saludando(self):
        return "Saludo desde el Servicio mascotas"
    def getMascota(self):
        mascota = Mascota()
        mascota.nombre = "Fernanda"
        mascota.raza = "Pitbull"
        return mascota

    def getMuchasMascotas(self):
        listamascotas = []
        gato = Mascota()
        gato.nombre = "Gato con botas"
        gato.raza = "Gato"
        listamascotas.append(gato)
        tortuga = Mascota()
        tortuga.nombre = "Gary"
        tortuga.raza = "Tortuga"
        listamascotas.append(tortuga)
        return listamascotas