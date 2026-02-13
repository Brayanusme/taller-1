#Solicitar el año de nacimiento y el año actual. Calcular y mostrar la edad de la persona
def ejercicio17():
    try:
            an = int(input("Ingrese su año de nacimiento: "))
            aa = int(input("Ingrese el año actual: "))
            ed = aa - an
            print ("Su edad es: ", ed)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio17()