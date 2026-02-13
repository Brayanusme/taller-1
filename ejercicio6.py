def ejercicio6():
    try:
            p = input("ingrese el nombre del producto: ")
            v = int(input("ingrese el valor del producto: "))
            c = int(input("ingrese la cantidad del producto: "))
            vt = v * c
            print ("del producto: ", p)
            print ("la cantidad a pagar es:", vt)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio6()