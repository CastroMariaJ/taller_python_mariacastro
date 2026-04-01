import json
import os
from persistencia import guardar_datos, cargar_datos
from tabulate import tabulate
ruta = 'Inventario.json'

categorias = ['Memorias', 'Cables', 'Laptops', 'Celulares']
registro_inventario = cargar_datos()

def registro_inventario():
    print(categorias)
    nombre = input("Ingrese la categoria: ").lower()
    
    try:
        cantidad = int(input("Ingrese la cantidad: "))
    except ValueError:
        print("\n error dado la cantidad debe ser en numero.")
    try:
        valor = float(input("Ingrese el Valor: "))
    except ValueError:
        print("\n el valor tiene que ser en numero ")

    inventario = {
        "categoria": nombre,
        "cantidad": cantidad,
        "valor": valor
     } 
    datos = cargar_datos()
    datos.append(inventario)
    guardar_datos(datos)
    


def visualizar():
    print("""
========================================
    Visualizacion del Inventario
========================================
""")
    datos = cargar_datos()
    if datos:
        print(tabulate(datos, headers="keys", tablefmt="grid"))
        total = sum(d['cantidad'] * d['valor'] for d in datos)
        print(f"\nTotal Valor: ${total:,.2f}")
    else:
        print("No hay registros")


def reporte():
    print("""
=======================================
        Reporte de Categorias
=======================================
""")
    datos = cargar_datos()
    if datos:
        unicas = list(set(d['categoria'].title() for d in datos))
        print("Categorias Unicas: ")
        for cat in unicas:
            print(f"  - {cat}")
    else:
        print("No hay registros")
