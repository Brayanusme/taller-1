#Solicitar la edad de una persona e indicar si es menor de edad, adulto o adulto mayor
def ejercicio18():
    try:
            ed = int(input("Ingrese su edad: "))
            if (ed < 18):
                print("Usted es menor de edad")
            elif (ed < 60):
                print("Usted es  mayor de edad")
            else:
                print("Usted es adulto mayor")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio18()