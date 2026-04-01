import os  
import json

def cargar_datos():
    ruta = 'Inventario.json'
    if os.path.exists(ruta):
        try:
            with open(ruta, 'r') as f:
                return json.load(f)
        except:
            print("Ocurrio un error inesperado")
    return []

def guardar_datos(registro_inventario):
    try:
        with open('Inventario.json', 'w') as f:
            json.dump(registro_inventario, f, indent=4)
        print("Datos guardados correctamente")
    except Exception as e:
        print(f"Error guardando: {e}")
    