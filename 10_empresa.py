employers = []
quant = int(input("Cuántos empleados hay?: "))

for emp in range(quant):
    name = input(f"Ingrese el nombre del empleado {(emp + 1)}: ")
    sale_1 = int(input("Ingrese la venta 1 del mes: "))
    sale_2 = int(input("Ingrese la venta 2 del mes: "))
    sale_3 = int(input("Ingrese la venta 3 del mes: "))
    average = (sale_1 + sale_2 + sale_3) / 3

    employers.append([name, sale_1, sale_2, sale_3, average])

for emp in employers:
    if emp[4] >= 6:
        print(f"Empleado: {emp[0]} || Promedio: Excelente")
    elif 3 <= emp[4] <= 5.9:
        print(f"Empleado: {emp[0]} || Promedio: Bien")
    elif 0 <= emp[4] < 3:
        print(f"Empleado: {emp[0]} || Promedio: Bajo rendimiento")

    


