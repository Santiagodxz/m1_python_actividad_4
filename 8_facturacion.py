"""
------------RESUELTO CON DICCIONARIOS--------
total_cost = 0
cost = 0
quant = int(input("Cuantas facturas desea ingresar: "))

for bill in range(quant):
    costumer = {}

    costumer['costumer'] = input(f"Ingrese el nombre del cliente #{(bill+1)}: ")
    costumer['valor'] = float(input(f"Ingrese valor de la factura: "))

    costumer['tipo'] = (input(f"1. Normal.\n2. Premium.\nIngrese el tipo de cliente: "))
    
    if costumer['tipo'] == "1":
        cost = costumer['valor'] * 0.95
        print(f"Valor total de la factura del cliente #{bill} es: {cost}")
    elif costumer['tipo'] == "2":
        cost = costumer['valor'] * 0.90
        print(f"Valor total de la factura del cliente #{bill}habitacion ocupada es: {cost}")

    total_cost += cost

print(f"El valor total de las facturas es: {total_cost}")
"""
bills = []
cost = 0
total_cost = 0

quant = int(input("Cuantas facturas desea ingresar: "))

for bill in range(quant):
    costumer = input(f"Ingrese el nombre del cliente #{(bill+1)}: ")
    value = float(input(f"Ingrese valor de la factura: "))
    type = (input(f"1. Normal.\n2. Premium.\nIngrese el tipo de cliente: "))
    bills.append([costumer, value, type])

for bill in bills:
    if bill[2] == "1":
        cost = bill[1] * 0.95
        print(f"El costo de la factura para el cliente {bill[0]} es: {cost}")
    elif bill[2] == "2":
        cost = bill[1] * 0.90
        print(f"El costo de la factura para el cliente {bill[0]} es: {cost}")

    total_cost += cost

print(f"El valor total de las facturas es: {total_cost}")
