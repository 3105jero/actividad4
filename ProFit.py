Tpuntos = 0
cants = int(input("¿Cuántas semanas se quiere registrar? "))

for i in range(cants):
    dias = int(input(f"Digite cuántos días asistió en la semana {i+1}: "))

    if dias < 0:
        print("No se permiten números negativos.")
        continue  # salta a la siguiente semana

    if dias >= 5:
        puntos = 10
    elif dias >= 3:
        puntos = 5
    else:
        puntos = 2

    Tpuntos += puntos
    print(f"Has ganado {puntos} puntos esta semana.")

print("Total de puntos acumulados:", Tpuntos)
