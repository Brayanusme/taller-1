#Solicitar el valor total de una compra. Si la compra supera los $200.000, aplicar un descuento del 10%. Mostrar el valor final a pagar.
def ejercicio7():
    try:
            pc = int(input("Ingrese el valor total de su compra: "))
            if (pc > 200000):
                descuento = pc *  0.10
                total = pc - descuento
                print("Su total a pagar es de: ", total)
            else:
                print("su total a pagar es de: ", pc)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio7()