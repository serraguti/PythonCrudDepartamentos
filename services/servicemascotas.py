from models.mascota import Mascota

class ServiceMascotas:
    def saludando(self):
        return "Saludo desde el Servicio mascotas"

    def getMascota(self):
        #creamos un nuevo objeto mascota
        mascota = Mascota()
        mascota.nombre = "Flounder"
        mascota.raza = "Pez"
        return mascota
    
    #Metodo para devolver muchas mascotas
    def getMuchasMascotas(self):
        listamascotas = []
        gato = Mascota()
        gato.nombre = "Gato con botas"
        gato.raza = "Gato"
        #Añadimos la mascota a nuestra lista
        listamascotas.append(gato)
        cangrejo = Mascota()
        cangrejo.nombre = "Sebastian"
        cangrejo.raza = "Cangrejo"
        listamascotas.append(cangrejo)
        return listamascotas