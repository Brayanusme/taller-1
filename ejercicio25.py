#Solicitar el número de ventas realizadas en el día y el valor de cada venta. Calcular el total vendido y el promedio por venta
def ejercicio25():
    try:
            nv = int(input("Ingrese el número de ventas realizadas: "))
            tv = 0
            for i in range(1, nv + 1):
                v = float(input(f"Ingrese el valor de la venta {i}: $"))
                tv += v
            p = tv / nv
            print(f"Total vendido: {tv:,.2f}")
            print(f"Promedio por venta: {p:,.2f}")
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio25()