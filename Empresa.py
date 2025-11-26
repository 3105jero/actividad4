empleado=int(input("cuantos empleados hay en la empresa? "))

for i in range(empleado):
    name=input(f"cual es el nombre del trabajador {i+1}")

    venta1=int(input("cual es el valor de la venta1: "))
    venta2=int(input("cual es el valor de la venta2: "))
    venta3=int(input("cual es el valor de la venta3: "))

    promedio=(venta1+venta2+venta3)/3

    if promedio>=6:
        print("muy teso, excelente")
    elif promedio >=3 and promedio<6:
        print("estuvo bien")
    else:
        print("esperaba mas")
    
print(f"{name} tuviste una puntuacion de {promedio}")
