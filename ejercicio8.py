def ejercicio8():
    try:
            precio = int(input("ingresar el valor de la venta: "))
            descuento = int(input("ingrese el descuento en decimal: "))
            total = precio * descuento
            tdescuento = precio - total
            print ("El total a pagar es: ", total)
            print ("El descuento realizado fue de: ", tdescuento)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio8()