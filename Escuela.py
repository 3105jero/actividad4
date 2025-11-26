students=int(input("cuantos estudiantes?"))

for students in range(students):
    nota1=float(input(f"ingrese la primera nota: "))
    nota2=float(input(f"ingrese la segunda nota: "))
    nota3=float(input(f"ingrese la tercera nota: "))

    prom=(nota1+nota2+nota3)/3

    print(f"el promedio del estudiante {(students+1)} es {prom}")

    if prom>=3 and prom <=5:
        print("aprobado")
    elif prom>=0:
        print("reprobado")
    else:
        print("numero no valido, el promedio es negativo")
