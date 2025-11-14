
quant = int(input("Cuantos vehículos desea reparar?: "))

for car in range(quant):
    hours = int(input(f"Vehículo #{(car+1)} - Horas de trabajo: "))
    total_hour = hours * 20000
    parts = int(input("Piezas cambiadas: "))
    total_parts = parts * 50000

    total = total_hour + total_hour
    print(f"Costo total del vehículo #{(car + 1)}: {total}")
    if hours > 10 or parts > 4:
        print("Dificultad: Compleja\n")
    else:
        (f"Costo total del vehículo: {total}")