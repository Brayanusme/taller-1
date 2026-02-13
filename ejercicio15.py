#Solicitar dos números enteros y mostrar cuál de ellos es mayor o si son iguales
def ejercicio15():
    try:
            ne1 = int(input("Ingrese el primer numero: "))
            ne2 = int(input("Ingrese el segundo numero: "))
            if (ne1 > ne2):
                print("El numero mayor es: ", ne1)
            elif (ne1 < ne2):
                print("El numero mayor es: ", ne2)
            else:
                print("Ambos son iguales")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio15()