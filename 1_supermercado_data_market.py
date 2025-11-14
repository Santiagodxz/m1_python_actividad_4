inventory = []
total_price = 0

quant = int(input("Cuantos productos desea agregar?: "))

for item in range(quant):

    product = {}

    product['name'] = input("Ingrese el nombre del producto: ")
    product['precio'] = float(input("Ingrese el precio del producto: "))
    product['cantidad'] = int(input("Ingrese la cantidad: "))
    
    inventory.append(product)

    expired = input("El producto está vencido?(s/n): ").lower()
    if expired != "s":
        print("Producto agregado con éxito!")
    else:
        inventory.pop()

for item in inventory:
    
    total_price += item['precio'] * item['cantidad']

print(f"El precio total de los productos es: ${total_price}")