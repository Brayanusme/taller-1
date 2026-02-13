#Solicitar el capital inicial, la tasa de interés y el número de períodos. Calcular el monto final
def ejercicio21():
    try:
            ci = float(input("Ingresa el capital inicial: "))
            ti = float(input("Ingresa la tasa de interes : "))
            np = int(input("Ingresa el número de períodos: "))
            td = ti / 100
            mf = ci * (1 + td) ** np
            print(f"Monto final: ${mf:,.2f}")

    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio21()