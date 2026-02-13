import os #interactua con el sistema operativo (archivos, directorios, rutas, variables de entorno)
import sys #Maneja la configuracion y el entrono del interprete de python (argumentos de linea de comandos, rutas de modulos)
import subprocess #Ejecuta comandos externos y programas, controlando sus entradas/salidas y errores
while True:
    print("------------------------------------------")
    print("Taller 1 - Algoritmos Basicos en Python")
    print("By Brayan Usme Gaviria")
    print("Menu Principal")
    print("------------------------------------------")
    for i in range(1, 26):
        print(f"Ejecutar Algoritmo{i}")
    print("0. SALIR\n")
    opcion = input("seleccione una opcion: ")
    if opcion == "0":
        print("SALIENDO ...")
        break
    if opcion.isdigit()and  1 <= int(opcion) <= 25:
        archivo = f"ejercicio{opcion}.py"
        if os.path.exists(archivo):
            subprocess.run([sys.executable, archivo])
        else:
            print(f"No existe {archivo}")
    else: 
        print("Opcion no valida")
    input ("\n Presione ENTER para continuar")