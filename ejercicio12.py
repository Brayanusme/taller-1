#Solicitar el valor de ventas mensuales. Si las ventas son mayores a $1.000.000, la comisión es del 10%; 
#de lo contrario, es del 5%. Mostrar la comisión
def ejercicio12():
    try:
            vmes = int(input("Ingrese el valor de las ventas de este mes: "))
            cmax = vmes * 0.10
            tmax = vmes + cmax
            cmin = vmes * 0.05
            tmin = vmes + cmin
            if(vmes > 1000000):
                print ("El total es de: ", tmax)
            else:
                print ("El total es: ", tmin)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio12()