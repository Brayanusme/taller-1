#Solicitar el valor total de ventas realizadas por un vendedor. Calcular una comisión del 5% y mostrar el total a recibir
def ejercicio11():
    try:
            vt = int(input("Ingrese el valor total de la venta: "))
            cm = vt * 0.05
            tt= vt + cm
            print ("El total a pagar es de: ", tt)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio11()