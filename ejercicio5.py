def ejercicio5():
    try:
            ht = int(input("ingrese las horas trabajadas: "))
            ph = int(input("ingrese el valor de su hora de trabajo: "))
            if (ht <= 40):
                st = ht * ph
            else:
                hn = 40
                hext = ht - 40
                snor = hn * ph
                sext = hext * (ph * 1.5)
                st = snor + sext
                print ("Salario total: ", st)
    except ValueError:
            print("Debes ingresar un numero valido")
if __name__ == "__main__":
    ejercicio5()