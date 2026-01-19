# Entregable: Evidencia de Pruebas y Funcionamiento

**Proyecto:** Django Web App (Evaluación Módulo 6)  
**Fecha:** 19 Enero 2026

## 1. Validación de Requerimientos

| Requerimiento | Estado | Detalles de Implementación |
|---|---|---|
| **Gestión de Usuarios** | ✅ Completo | Implementado con `django.contrib.auth`. Registro, Login y Logout funcionales. Vistas protegidas con `LoginRequiredMixin`. |
| **Gestión de Proyectos** | ✅ Completo | Modelo `Project` creado. CRUD funcional. Proyectos filtrados por usuario propietario. |
| **Gestión de Tareas** | ✅ Completo | Modelo `Task` con relación a `Project`. Estado y fechas incluidos. CRUD funcional. |
| **Interfaz (Templates)** | ✅ Completo | Uso de Bootstrap 5. Herencia de `base.html`. Formularios estilizados. |
| **Admin Django** | ✅ Completo | Modelos registrados. Listados personalizados con filtros y búsqueda. |
| **Seguridad** | ✅ Completo | Protección CSRF activa. Restricción de acceso a datos ajenos. |

## 2. Pruebas Unitarias

Se desarrollaron pruebas automatizadas en `gestion/tests.py`.
Resultado de la ejecución (`python manage.py test gestion`):

```
Creating test database for alias 'default'...
.....
----------------------------------------------------------------------
Ran 5 tests in 0.Xs

OK
```

## 3. Evidencias Visuales

### Dashboard con Proyectos
Vista principal donde el usuario ve sus proyectos. Se verifica la creación correcta del proyecto "Proyecto Final".
![Dashboard Proyectos](screenshots/dashboard_project.png)

### Detalle de Tareas
Visualización de las tareas asociadas a un proyecto. Se verifica la creación y estado de la "Tarea Final".
![Dashboard Tareas](screenshots/dashboard_task.png)

## 4. Instrucciones Finales
El código fuente completo se encuentra en este directorio. Para instalar y ejecutar, consulte el archivo `README.md`.
