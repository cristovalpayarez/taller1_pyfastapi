#!/bin/bash

# Crear carpetas principales y subcarpetas
mkdir -p src/models src/views src/templates data tests

# Crear archivos vacíos
touch src/main.py
touch src/models/aprendiz_model.py
touch src/views/aprendiz_view.py
touch src/templates/aprendiz_template.py
touch data/aprendices.json
touch tests/test_models.py
touch tests/test_views.py
touch .gitignore
touch README.md
touch requirements.txt

echo "¡Estructura de directorios y archivos creada con éxito!"