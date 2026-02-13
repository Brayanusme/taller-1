#Solicitar la cantidad inicial de un producto en inventario, la cantidad vendida y la cantidad recibida. Calcular el inventario final
def ejercicio22():
    try:
            ini = float(input("Ingrese la cantidad inicial del producto: "))
            cv = float(input("Ingrese la cantidad vendida: "))
            cr = float(input("Ingrese la cantidad recibida: "))
            ifin = ini - cv + cr
            print ("el inventario final es de: ", ifin)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio22()