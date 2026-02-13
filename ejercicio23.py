#Solicitar el peso de un paquete. Si pesa hasta 5 kg, el envío cuesta $10.000; si pesa más, cuesta $20.000. Mostrar el valor del envío
def ejercicio23():
    try:
            p = float(input("Ingrese el peso del paquete: "))
            if p <= 5:
                ce = 10000
            else:
                ce = 20000
            print(f"El costo del envío es: ${ce:,}")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio23()