cars=int(input("cuantos vehiculos hay? "))
for i in range(cars):
    time= int(input(f"cuanntas horas de trabajo en el carro {i+1}: "))
    pieces=int(input(f"cuantas piezas se cambiaron en el carro {i+1}:"))
    time_hora=time*20000
    print(f"su precio por horas del trabajo es de {time_hora}")
    piece1=pieces*50000
    print(f"el valor por las piezas cambiadas es de {piece1}")
    value=time_hora+piece1
    if time>10 or pieces>4:
        print(f"tu auto es complejo de arreglar su valor de tiempo y piezas es de: {value}")
    elif time>0 or pieces<=4:
        print(f"su daño en el auto no es la gran cosa su valor es de {value}")   
    else:
        ("numero no valido")
