facturas=int(input("ingrese la cantidad de facturas que desea? "))
for i in range(facturas):
    valor=int(input(f"ingrese el valor de la factura del cliente {i+1}: "))
    tipo=input(f"ingrese el tipo de cliente que es el cliente {i+1}: normal o vip: ").lower()
    descuenton=valor*0.95
    descuentovip=valor*0.90
    if tipo=="normal":
        print(f"el descuento es del 5% su valor pasa de {valor} a {descuenton}")
    elif tipo=="vip":
        print(f"el descuento es del 10% su valor pasa de {valor} a {descuentovip}")
    else:
        print(f"no se enocntro este tipo de cliente, si no eres cliente su valor es de {valor}")


