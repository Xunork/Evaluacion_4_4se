# Catálogo Online - API REST (ES4)

API REST del catálogo de una ferretería hecha con Django REST Framework y autenticación JWT.

## Requisitos

- Python 3
- MySQL o MariaDB

## Instalación

1. Crear y activar el entorno virtual:

```
python -m venv venv
venv\Scripts\activate
```

En Linux: `source venv/bin/activate`

2. Instalar dependencias:

```
pip install -r requirements.txt
```

3. Crear la base de datos en MySQL:

```
CREATE DATABASE catalogo_es4 CHARACTER SET utf8mb4;
```

4. Copiar `.env.example` como `.env` y completar los datos de MySQL y el `SECRET_KEY`.

5. Migrar, poblar y crear el superusuario:

```
python manage.py migrate
python manage.py poblar
python manage.py createsuperuser
```

6. Levantar el servidor:

```
python manage.py runserver
```

## Rutas

| Método | Ruta | Acceso |
|--------|------|--------|
| GET | /api/productos/ | Público |
| GET | /api/productos/{id}/ | Público |
| POST | /api/productos/ | Solo administrador con token |
| PUT / PATCH | /api/productos/{id}/ | Solo administrador con token |
| DELETE | /api/productos/{id}/ | Solo administrador con token |
| POST | /api/token/ | Obtener token |
| POST | /api/token/refresh/ | Refrescar token |

Páginas web:

- `/` página de inicio
- `/catalogo/` catálogo con buscador y filtro por categoría
- `/productos/{id}/` detalle del producto
- `/admin/` administración de Django

## Pruebas

Con el servidor corriendo:

```
bash coleccion_pruebas.sh
```

La colección usa el usuario `admin` con clave `admin123`. Si el superusuario es otro, cambiar `USUARIO` y `CLAVE` al inicio del archivo. Los resultados están en `pruebas_api.md`.
