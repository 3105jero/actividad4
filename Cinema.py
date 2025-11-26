
peli = []
cantp=int(input("cuantas peliculas hay en cartelera? "))
for i in range(cantp):
    duracion={}
    duracion['duracion']=int(input("dijite el tiempo de cada pelicula(min)"))
    peli.append(duracion)

for a in (peli):
    if a['duracion'] <= 100:
        print("corta")
    elif a['duracion'] >100 and a['duracion'] <=150:
        print("mediana")
    else:
        print("larga")

        