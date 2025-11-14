
def average(grade_1, grade_2, grade_3):
    average = (grade_1 + grade_2 + grade_3)/3
    return average

grades = []
quant = int(input("Cuantos estudiantes?: "))

for student in range(quant):

    grade_1 = float(input(f"\nIngrese la primera nota del estudiante {(student + 1)} entre 0.0 y 5.0: "))
    grade_2 = float(input(f"Ingrese la segunda nota del estudiante {(student + 1)} entre 0.0 y 5.0: "))
    grade_3 = float(input(f"Ingrese la tercera nota del estudiante {(student + 1)} entre 0.0 y 5.0: "))
    grades.append([grade_1, grade_2, grade_3])

for pos, student in enumerate(grades):
    prom = average(*student)
    if prom >= 3.0:
        print(f"El promedio del estudiante {pos + 1} es: {prom:.2f} ¡APROBADO!")
    else:
        print(f"El promedio del estudiante {pos + 1} es: {prom:.2f} ¡REPROBADO!")
