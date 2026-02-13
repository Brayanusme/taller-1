#Solicitar un número entero e indicar si es par o impar
def ejercicio16():
    try:
            n = int(input("ingrese un numero: "))
            if (n % 2 == 0):
                print ("El numero es par")
            else:
                print ("El numero es impar")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio16()