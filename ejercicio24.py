#Solicitar el consumo de agua en metros cúbicos y el valor por metro cúbico. Calcular el valor total de la factura
def ejercicio24():
    try:
            c = float(input("Ingrese el consumo de agua: "))
            v = float(input("Ingrese el valor por metro cúbico: "))
            tf = c * v
            print(f"El valor total de la factura es: {tf:,.2f}")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio24()