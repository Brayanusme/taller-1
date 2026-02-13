def ejercicio2():
    try:
            base = int(input("ingrese la base del rectangulo:"))
            altura = int(input("ingrese la altura del rectangulo:"))
            area = base * altura
            print ("el area del rectangulo es:", area)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio2()