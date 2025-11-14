weeks = int(input("Cuantas semanas quiere registrar?: "))
total_points = 0

for week in range(weeks):
    days = int(input(f"Cuantos días entrenó en la semana {(week) + 1}: "))
    if days >= 5:
        print("Ganaste: +10 puntos")
        points = 10
    elif 3 < days < 4:
        print("Ganaste: +5 puntos")
        points = 5
    elif days < 3:
        print("Ganaste: +2 puntos")
        points = 2
    else:
        print("No obtuviste puntos")

    total_points += points

print(f"Obtuviste un total de {total_points} puntos")