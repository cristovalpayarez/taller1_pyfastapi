# Sistema de Registro de Aprendices SENA

Proyecto en Python para la gestión de aprendices del SENA mediante una interfaz de consola. Permite registrar la información básica de un aprendiz (tipo y número de documento, nombres, apellidos, ficha y programa) siguiendo una arquitectura por capas (modelo - vista).

## 📋 Descripción

Este proyecto implementa un sistema sencillo de registro de aprendices que solicita los siguientes datos por consola:

- Tipo de documento
- Número de documento
- Nombres (y/o apellidos)
- Número de ficha
- Nombre del programa

La información registrada se almacena en memoria (y opcionalmente puede persistirse en un archivo JSON dentro de la carpeta `data/`).

## 🗂️ Estructura del proyecto

```
taller1_pyfastapi/
├── src/
│   ├── main.py                     # Punto de entrada de la aplicación
│   ├── models/
│   │   └── aprendiz_model.py       # Lógica de datos y registro de aprendices
│   ├── views/
│   │   └── aprendiz_view.py        # Interacción con el usuario (consola)
│   └── templates/
│       └── aprendiz_template.py    # Plantillas/formato de presentación de datos
├── data/
│   └── aprendices.json             # Almacenamiento de los aprendices registrados
├── tests/
│   ├── test_models.py              # Pruebas unitarias de los modelos
│   └── test_views.py               # Pruebas unitarias de las vistas
├── .gitignore
├── README.md
└── requirements.txt
```

> **Nota:** los nombres de archivos y funciones deben mantenerse consistentes entre `models` y `views` (por ejemplo, si la vista llama a `registrar_trainee`, el modelo debe exponer una función con el mismo nombre exacto).

## ⚙️ Requisitos

- Python 3.10 o superior
- (Opcional) Entorno virtual `venv`

Las dependencias del proyecto se listan en `requirements.txt`. Actualmente el proyecto no requiere librerías externas adicionales a la biblioteca estándar de Python.

## 🚀 Instalación

1. Clona el repositorio:
   ```bash
   git clone <url-del-repositorio>
   cd taller1_pyfastapi
   ```

2. (Opcional) Crea y activa un entorno virtual:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux / Mac
   source venv/bin/activate
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Uso

Ejecuta el archivo principal desde la raíz del proyecto:

```bash
python src/main.py
```

El programa solicitará por consola la siguiente información:

```
Ingrese el tipo de documento: cc
Ingrese el número de documento: 54611
Ingrese el número del aprendiz: cristoval
Ingrese el número de la ficha: 3406204
Ingrese el nombre del programa: adso
```

Y confirmará el registro exitoso del aprendiz.

## 🧪 Pruebas

Para ejecutar las pruebas unitarias del proyecto:

```bash
python -m unittest discover tests
```

## 📁 Datos

Los registros se pueden almacenar en `data/aprendices.json` para mantener la persistencia entre ejecuciones del programa.

## 🛠️ Tecnologías utilizadas

- Python 3
- Módulo estándar `json` (para persistencia de datos)

## 📌 Notas de desarrollo

- Este proyecto sigue una arquitectura simple separada en capas: **modelo** (lógica y datos), **vista** (interacción con el usuario) y **plantilla** (formato de presentación).
- Se recomienda mantener consistencia en el idioma de los nombres de funciones y variables (español o inglés) en todo el proyecto para evitar errores como `AttributeError` por nombres de función que no coinciden entre módulos.

## ✍️ Autor

Proyecto desarrollado como parte de un taller de programación en Python.