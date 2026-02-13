#Solicitar la nota de tres actividades: talleres (30%), examen parcial (30%) y examen final (40%). Calcular la nota definitiva
def ejercicio14():
    try:
        tl = int(input("Ingrese su promedio de nota en talleres: "))
        ep = int(input("Ingrese la nota de su exament parcial: "))
        ef = int(input("Ingrese su nota en el examen final: "))
        nf = (tl * 0.30) + (ep * 0.30) + (ef * 0.40)
        print ("Su nota final es: ", nf)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio14()