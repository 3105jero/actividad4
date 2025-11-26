cant=int(input("ingrese cuantos paquetes hay? "))
contadorn=0
contadore=0
contadoru=0
for i in range(cant):
    text=(input(f"el pequete {i+1} es normal/express/urgente? ")).lower()
    if text=="normal":
        contadorn+=1
    elif text=="express":
        contadore+=1
    elif text=="urgente":
        contadoru+=1
    else:
        print("tipo no reconocido")
    
print(f"en los paquetes tienes: {contadorn} normales, {contadore} express y {contadoru} urgentes")

