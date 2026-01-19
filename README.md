# Gestor de Proyectos Django

Aplicación web desarrollada con Django para la gestión eficiente de proyectos y tareas. Este proyecto es parte de la Evaluación del Módulo #6.

## Características

- **Gestión de Usuarios**: Registro, inicio de sesión y cierre de sesión.
- **Proyectos**: Creación, edición y eliminación de proyectos.
- **Tareas**: Gestión de tareas asociadas a proyectos con estados (Pendiente, En Progreso, Completada).
- **Seguridad**: Acceso restringido a usuarios autenticados. Cada usuario solo ve y gestiona sus propios proyectos.
- **Interfaz**: Diseño responsive utilizando Bootstrap 5.

## Requisitos Previos

- Python 3.10 o superior.
- Git.

## Instalación

1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/JoaoCorozo/Ev_Modulo06.git
    cd Ev_Modulo06
    ```

2.  **Crear y activar un entorno virtual:**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate
    
    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Aplicar migraciones:**
    ```bash
    python manage.py migrate
    ```

5.  **Ejecutar el servidor de desarrollo:**
    ```bash
    python manage.py runserver
    ```

6.  **Acceder a la aplicación:**
    Abre tu navegador en `http://127.0.0.1:8000/`.

## Pruebas

El proyecto incluye pruebas unitarias para asegurar el correcto funcionamiento de los modelos y vistas.

Para ejecutar las pruebas:
```bash
python manage.py test gestion
```

## Estructura del Proyecto

- `config/`: Configuración principal del proyecto.
- `gestion/`: Aplicación principal (Modelos, Vistas, URLs).
- `templates/`: Plantillas HTML.
- `static/`: Archivos estáticos (CSS, JS, Imágenes).
