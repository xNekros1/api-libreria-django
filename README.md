# 📚 API REST - Sistema de Matrículas

API REST desarrollada con **Django Rest Framework** y **MySQL** para gestionar cursos, alumnos, sucursales y matrículas.

## 🛠️ Tecnologías

- Python 3
- Django 5.2
- Django Rest Framework
- MySQL
- django-filters

## Modelo de Datos

| Modelo | Campos principales |
|---|---|
| **Curso** | codigo (PK), nombre, valor |
| **Alumno** | rut (PK), nombre, apellido_paterno, apellido_materno, direccion, email, fono |
| **Sucursal** | codigo (PK), nombre, ciudad |
| **Matricula** | codigo (PK), curso (FK), alumno (FK), sucursal (FK), fecha |

## Instalación

```bash
# Clonar repositorio
git clone https://github.com/xNekros1/api-libreria-django.git
cd api-libreria-django

# Instalar dependencias
pip install django djangorestframework django-filter mysqlclient

# Crear la base de datos en MySQL
# CREATE DATABASE evaluacion4;

# Aplicar migraciones
python manage.py migrate

# Iniciar servidor
python manage.py runserver
```

## 🔗 Endpoints

Base URL: `http://localhost:8000/api/v1/`

| Método | Endpoint | Descripción |
|---|---|---|
| GET / POST | `/cursos/` | Listar y crear cursos (incluye matrículas asociadas) |
| GET / PUT / DELETE | `/cursos/{id}/` | Detalle, editar o eliminar curso |
| GET / POST | `/alumnos/` | Listar y crear alumnos |
| GET / PUT / DELETE | `/alumnos/{id}/` | Detalle, editar o eliminar alumno |
| GET / POST | `/sucursales/` | Listar y crear sucursales (incluye cantidad de matrículas) |
| GET / PUT / DELETE | `/sucursales/{id}/` | Detalle, editar o eliminar sucursal |
| GET / POST | `/matriculas/` | Listar y crear matrículas |
| GET / PUT / DELETE | `/matriculas/{id}/` | Detalle, editar o eliminar matrícula |

## 🔍 Filtros

- **Cursos, Alumnos, Sucursales** → búsqueda por texto con `?search=`
- **Matrículas** → filtro exacto por `?curso=`, `?alumno=`, `?sucursal=`, `?fecha=`

**Ejemplos:**
```
GET /api/v1/alumnos/?search=nicolas
GET /api/v1/matriculas/?curso=1&sucursal=2
```

## ✨ Características destacadas

- JSON de **Curso** incluye lista de matrículas asociadas
- JSON de **Sucursal** incluye el conteo total de matrículas (`cantidad_matriculas`)
- CRUD completo en todos los recursos vía `ModelViewSet`
