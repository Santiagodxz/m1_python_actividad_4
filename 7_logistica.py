packages = []

normal = 0
express = 0
urgent = 0

quant = int(input("Cuántos paquetes deseas ingresar?: "))

for item in range(quant):
    pack_type = input(f"Que tipo de paquete es el paquete #{(item + 1)}: \n1.Normal.\n2.Express.\n3.Urgente\n")
    packages.append([pack_type])

for pack in packages: 
    if pack[0] == "1":
        normal += 1
    elif pack[0] == "2":
        express += 1
    elif pack[0] == "3":
        urgent += 1
    else:
        print("No ingresó una opción válida")

print(f"Hay {normal} de paquetes normales")
print(f"Hay {express} de paquetes express")
print(f"Hay {urgent} de paquetes urgentes")