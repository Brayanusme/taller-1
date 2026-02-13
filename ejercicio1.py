def ejercicio1():
    try:
            x = int(input("ingrese numero entero: "))
            y = int(input("ingrese numero entero: "))
            z = int(input("ingrese numero entero: "))
            #procesos
            suma = x + y + z 
            promedio = suma / 3
            #salidas
            print("la suma total es: ", suma)
            print("El promedio es:", promedio)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio1()