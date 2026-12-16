from services.servicemascotas import ServiceMascotas
print("Probando servicios")
service = ServiceMascotas()
respuesta = service.saludando()
print(respuesta)
mascota = service.getMascota()
print(f"Nombre: {mascota.nombre} - Raza: {mascota.raza}")
lista = service.getMuchasMascotas()
for mas in lista:
    print(f"{mas.nombre} - {mas.raza}")
print("Fin de programa")