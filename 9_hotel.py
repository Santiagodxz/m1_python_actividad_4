"""
-------------- EJERCICIO CON DICCIONARIO
occupied = []
available = []

quant = int(input("Cuántas habitaciones tienes?: "))

for val in range(quant):
    room_num = int(input("Ingrese el número de la habitación: "))
    is_occupied = input("La habitación está ocupada? (s/n): ").lower()
    if is_occupied != "s":
        available.append(room_num) 
    else:
        occupied.append(room_num)

print(f"Las habitaciones libres son: {available}")
print(f"Habitaciones libres: {len(available)} || Habitaciones ocupadas: {len(occupied)}")
"""

rooms = []
available = []
counter = 0

quant = int(input("Cuántas habitaciones tienes?: "))

for val in range(quant):
    room_num = int(input("Ingrese el número de la habitación: "))
    is_occupied = input("La habitación está ocupada? (s/n): ").lower()
    rooms.append([room_num, is_occupied])

for room in rooms:
    if room[1] != "s":
        available.append(room[0])

print(f"Habitaciones libres: {available}")
print(f"Habitaciones Libres: {len(available)}\nHabitaciones Ocupadas: {(len(rooms)- len(available))}")
