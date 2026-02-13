#Solicitar tres notas de un estudiante. Calcular el promedio e indicar si aprueba (promedio mayor o igual a 3.0)
def ejercicio13():
    try:
            n1 = int(input("Ingrese la primera nota del estudiante: "))
            n2 = int(input("Ingrese la segunda nota del estudiante: "))
            n3 = int(input("Ingrese la tercera nota del estudiante: "))
            t = n1 + n2 + n3
            prom = t / 3
            if (prom > 3):
                print("Felicidades por aprovar con promedio de: ", prom)
            else:
                print("La proxima sera mejor, no te rindas, tu promedio es de: ", prom)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio13()