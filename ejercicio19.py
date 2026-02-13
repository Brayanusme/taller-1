#Solicitar un valor en pesos colombianos y convertirlo a dólares, usando una tasa de cambio ingresada por el usuario
def ejercicio19():
    try:
            p = float(input("ingrese el valor en pesos colombianos: "))
            tc = float(input("ingresa la tasa de cambio: "))
            dl = p / tc
            print(f"{p} pesos equivalen a {dl:.2f} dolares")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio19()