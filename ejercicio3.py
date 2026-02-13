#ejercicios numero 3
def ejercicio3():
    try:
            c = int(input("ingrese la temperatura en grados celsius:"))
            f = (c * 9/5) + 32
            print ("en grados Fahrenheit es:", f)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio3()
