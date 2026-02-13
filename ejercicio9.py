def ejercicio9():
    try:
            v = int(input("ingrese el valor del objeto: "))
            iva = v * 0.19
            vt = v + iva
            print ("Su valor total es de: ", vt)
            print ("El iva fue de: ", iva)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio9()