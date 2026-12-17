from services.serviceempleados import ServiceEmpleados
print("Program empleados Oracle")
service = ServiceEmpleados()
print("1.- Todos los empleados")
print("2.- Buscar empleado")
print("Seleccione una opción")
opcion = int(input())
if (opcion == 1):
    lista = service.getEmpleados()
    for emp in lista:
        print(f"{emp.idempleado} - {emp.apellido} - {emp.oficio} - {emp.salario} - {emp.departamento}")
elif (opcion == 2):
    id = int(input("Introduzca id de empleado: "))
    empleado = service.buscarEmpleado(id)
    print(f"{empleado.idempleado} - {empleado.apellido} - {empleado.oficio} - {empleado.salario} - {emp.departamento}")
print("Fin de programa")