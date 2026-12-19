# Portafolio Personal y Catálogo de Videojuegos Indie

Aplicación web desarrollada en **Python y Django** que presenta una landing page personal y una segunda vista dinámica con un catálogo de videojuegos indie renderizado desde el backend.

## Funcionalidades
- ** Pagina personal (`/`):** presentación con datos cargados dinámicamente desde un diccionario de contexto en `views.py`.
- **Catálogo de videojuegos indie (`/videojuegos/`):** listado dinámico generado con bucles `{% for %}` a partir de colecciones de datos en el controlador.
- **Navegación integrada:** barra de navegación funcional entre la vista principal y el catálogo.
- **Gestión de archivos estáticos:** estilos CSS e imágenes locales cargadas mediante `{% load static %}`.

## Tecnologías
- Python
- Django
- HTML5 / CSS3

## Estructura del proyecto
```text
├── FernandoEV1/        # Configuración principal del proyecto (settings, urls)
├── miPrimeraApp/       # Aplicación Django y controladores (views.py)
├── templates/          # Plantillas HTML (index.html, videojuegos.html)
├── static/             # Archivos estáticos (css, img, js)
├── manage.py
└── requirements.txt
