from services.servicedepartamentos import ServiceDepartamentos
print("Crud departamentos Oracle")
service = ServiceDepartamentos()
print("1.- Insertar departamento")
print("Seleccione una opción")
opcion = int(input())
if (opcion == 1):
    id = int(input("Id del nuevo departamento: "))
    nom = input("Nombre departamento: ")
    loc = input("Localidad: ")
    respuesta = service.insertarDepartamento(id, nom, loc)
    print(f"Departamentos insertados: {respuesta}")
print("Fin de programa")
