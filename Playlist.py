generos = []
repetidos = set()
cantidadc = int(input("¿Cuántas canciones quieres ingresar? "))

for i in range(cantidadc):
    genero = input(f"Ingrese el género de la canción {i+1}: ").lower()

    if genero in generos:
        repetidos.add(genero)
    generos.append(genero)

if repetidos:
    print("Géneros repetidos:")
    for g in repetidos:
        print("-", g)
else:
    print("No hay géneros repetidos.")



