#Solicitar el capital, la tasa de interés y el tiempo en meses. Calcular el interés simple y el valor total a pagar
def ejercicio20():
    try:
            cap = int(input("Ingrese el capital: "))
            tas = int(input("Ingrese la tasa de interes: "))
            mes = int(input("Ingrese la cantidad de meses: "))
            añ = mes / 12
            inte =cap * (tas / 100) * añ
            t = cap + inte
            print(f"interes simple: {inte:.2f}")
            print(f"total a pagar: {t:.2f}")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio20()