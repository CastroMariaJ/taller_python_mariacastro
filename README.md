# 📦 Sistema CLI de Gestión de Inventario en Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JSON Storage](https://img.shields.io/badge/Storage-JSON-000000?style=for-the-badge&logo=json&logoColor=white)
![Tabulate](https://img.shields.io/badge/Formatting-Tabulate-FF6F00?style=for-the-badge)
![Status](https://img.shields.io/badge/Estado-Completado-brightgreen?style=for-the-badge)

**taller_python_mariacastro** es una aplicación de consola en Python diseñada bajo una arquitectura modular de tres capas (interfaz, persistencia y procesamiento). Permite la administración, registro y visualización en tablas de productos clasificados por categorías con almacenamiento persistente en JSON.

---

## 📑 Tabla de Contenidos
- [✨ Características Principales](#-características-principales)
- [🏗️ Arquitectura del Sistema](#️-arquitectura-del-sistema)
- [🛠️ Tecnologías Utilizadas](#️-tecnologías-utilizadas)
- [📂 Estructura del Proyecto](#-estructura-del-proyecto)
- [🚀 Instalación y Ejecución](#-instalación-y-ejecución)
- [💡 Uso del Sistema](#-uso-del-sistema)
- [👤 Autoría](#-autoría)

---

## ✨ Características Principales

- 📝 **Registro de Productos**: Captura interactiva de datos (categoría, cantidad y valor unitario) con validaciones para evitar valores no numéricos.
- 💾 **Persistencia Automática en JSON**: Almacenamiento y lectura permanente de registros en `Inventario.json`.
- 📊 **Visualización de Tablas Formateadas**: Presentación limpia en consola mediante la biblioteca `tabulate` (formato *grid*) con cálculo automático del valor total del inventario.
- 📑 **Reporte de Categorías Únicas**: Filtrado y desplegado de categorías existentes (*Memorias*, *Cables*, *Laptops*, *Celulares*).
- 🔁 **Menú Interactivo**: Consola continua con manejo estructurado de opciones y salida controlada.

---

## 🏗️ Arquitectura del Sistema

El proyecto implementa separación de responsabilidades en 3 módulos clave:

```mermaid
graph TD
    A[menu.py - Interfaz CLI] -->|Llama a funciones| C[procesamiento.py - Lógica de Negocio]
    C -->|Guarda / Carga datos| B[persistencia.py - Capa de Datos]
    B <-->|Lectura y Escritura| D[(Inventario.json)]
```

- **`menu.py`**: Punto de entrada de la aplicación. Gestiona el ciclo principal del menú y la interacción con el usuario.
- **`procesamiento.py`**: Contiene la lógica de negocio (registro de items, cálculo de totales, reportes de categorías y renderizado con `tabulate`).
- **`persistencia.py`**: Capa de datos encargada de la lectura (`cargar_datos`) y escritura (`guardar_datos`) en el archivo `Inventario.json`.

---

## 🛠️ Tecnologías Utilizadas

- **Python 3**: Lenguaje principal de desarrollo.
- **Módulo `json`**: Manejo de serialización y deserialización de estructuras de datos.
- **Módulo `os`**: Manejo de rutas del sistema de archivos.
- **Biblioteca `tabulate`**: Formateador de tablas en texto plano para la consola.

---

## 📂 Estructura del Proyecto

```file-tree
taller_python_mariacastro/
├── menu.py                 # Script ejecutable principal (Interfaz de usuario)
├── procesamiento.py        # Módulo de procesamiento y cálculo de negocio
├── persistencia.py         # Módulo de lectura/escritura JSON
├── Inventario.json         # Base de datos local en formato JSON (generado automáticamente)
└── README.md               # Documentación oficial del proyecto
```

---

## 🚀 Instalación y Ejecución

### Requisitos Previos:
- Tener instalado Python 3.x.
- Instalar la biblioteca `tabulate`:
  ```bash
  pip install tabulate
  ```

### Pasos de Ejecución:
1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/CastroMariaJ/taller_python_mariacastro.git
   cd taller_python_mariacastro
   ```

2. **Ejecutar el programa principal**:
   ```bash
   python menu.py
   ```

---

## 💡 Uso del Sistema

Al ejecutar `python menu.py`, verás el siguiente menú interactivo:

```text
=====================================         
            Menu Principal
=====================================
1. Registrar
2. Visualizar
3. Reporte de categorias
4. Salir          
=====================================
```

1. Selecciona `1` para ingresar un nuevo artículo (categoría, cantidad y costo).
2. Selecciona `2` para ver el inventario tabulado y la sumatoria total en dinero.
3. Selecciona `3` para ver el listado único de categorías registradas.

---

## 👤 Autoría

Desarrollado por **María Castro** ([@CastroMariaJ](https://github.com/CastroMariaJ)).
