habitaciones=int(input("ingrese la cantidad de habitaciones: "))
nolibres=[]
libres=[]
for i in range(habitaciones):
    numberh=int(input("ingrese el numero de la habitacion "))
    validacion=input(f"la habitacion {numberh} esta ocuapada? si/no").lower()


    if validacion == "si":
        nolibres.append(numberh)
    elif validacion =="no":
        libres.append(numberh)
    else:
        print("valor invalido, no escribiste si o no")

print(f"las habitaciones libres son estas: {libres}")
print(f"hay un total de {habitaciones} habitaciones de las cuales {libres} son libres y las {nolibres} ya estan ocupadas")