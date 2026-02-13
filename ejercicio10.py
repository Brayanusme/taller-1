#Solicitar la cantidad de productos comprados y el precio de cada uno. Calcular el total de la compra
def ejercicio10():
    try:
        c = int(input("¿Cuántos productos compraste? "))
        t = 0
        for i in range(c):
            p = float(input(f"Ingresa el precio del producto {i + 1}: $"))
            ct += p
            print(f"El total de la compra es: {ct:.2f}")
            
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio10()