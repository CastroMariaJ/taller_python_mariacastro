import os 
import json 
from persistencia import cargar_datos, guardar_datos
from procesamiento import registro_inventario, visualizar, reporte

ruta = 'Inventario.json'

def menu():
    while True:
        print("""
    =====================================         
                Menu Principal
    =====================================
    1. Registrar
    2. Visualizar
    3. Reporte de categorias
    4. Salir          
    =====================================           
              """)
        
        opcion = input("Ingrese una opcion: ")
        
        if opcion == '1':
            registro_inventario()
        elif opcion == '2':
            visualizar()
        elif opcion == '3':
            reporte()
        elif opcion == '4':
            print("Saliendo del programa...")
            break
        else:
            print("Opcion no valida.")
menu()
