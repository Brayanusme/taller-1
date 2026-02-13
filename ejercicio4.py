def ejercicio4():
    try:
            h = int(input("ingrese la cantidad de horas trabajadas en la semana:" ))
            p = int(input("ingrese el valor de sus horas de trabajo: "))
            pg = h * p
            print ("lo que se te debe pagar en esta semana de trabajo es: ", pg)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio4()