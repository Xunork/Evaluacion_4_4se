# Pruebas de la API

Colección de pruebas: `coleccion_pruebas.sh` (comandos curl).

Para ejecutarla, con el servidor corriendo en `http://localhost:8000`:

```
bash coleccion_pruebas.sh
```

## Resultados

Ejecución del 08-12-2026, contra la base de datos MySQL con los 40 productos cargados.

| N° | Prueba | Petición | Esperado | Obtenido | Resultado |
|----|--------|----------|----------|----------|-----------|
| 1 | Obtener token (superusuario) | POST /api/token/ | 200 | 200 | OK |
| 2 | Obtener token con clave incorrecta | POST /api/token/ | 401 | 401 | OK |
| 3 | Listado de productos | GET /api/productos/ | 200 | 200 | OK |
| 4 | Detalle de producto existente | GET /api/productos/1/ | 200 | 200 | OK |
| 5 | Detalle de producto inexistente | GET /api/productos/9999/ | 404 | 404 | OK |
| 6 | Crear producto válido con token | POST /api/productos/ | 201 | 201 | OK |
| 7 | Crear producto inválido con token | POST /api/productos/ | 400 | 400 | OK |
| 8 | Crear producto sin token | POST /api/productos/ | 401 | 401 | OK |
| 9 | Actualizar producto completo | PUT /api/productos/{id}/ | 200 | 200 | OK |
| 10 | Actualizar solo el stock | PATCH /api/productos/{id}/ | 200 | 200 | OK |
| 11 | Actualizar con precio inválido | PATCH /api/productos/{id}/ | 400 | 400 | OK |
| 12 | Actualizar sin token | PATCH /api/productos/{id}/ | 401 | 401 | OK |
| 13 | Eliminar sin token | DELETE /api/productos/{id}/ | 401 | 401 | OK |
| 14 | Eliminar producto con token | DELETE /api/productos/{id}/ | 204 | 204 | OK |
| 15 | Ver producto eliminado | GET /api/productos/{id}/ | 404 | 404 | OK |
| 16 | Escribir con token inválido | POST /api/productos/ | 401 | 401 | OK |
| 17 | Refrescar token | POST /api/token/refresh/ | 200 | 200 | OK |
| 18 | Reutilizar refresh ya usado | POST /api/token/refresh/ | 401 | 401 | OK |

`{id}` es el id del producto creado en la prueba 6.

Salida de la ejecución:

```
1. Obtener token (superusuario) | esperado: 200 | obtenido: 200 | OK
2. Obtener token con clave incorrecta | esperado: 401 | obtenido: 401 | OK
3. Listado de productos | esperado: 200 | obtenido: 200 | OK
4. Detalle de producto existente | esperado: 200 | obtenido: 200 | OK
5. Detalle de producto inexistente | esperado: 404 | obtenido: 404 | OK
6. Crear producto valido con token | esperado: 201 | obtenido: 201 | OK
7. Crear producto invalido con token | esperado: 400 | obtenido: 400 | OK
8. Crear producto sin token | esperado: 401 | obtenido: 401 | OK
9. Actualizar producto completo (PUT) | esperado: 200 | obtenido: 200 | OK
10. Actualizar solo el stock (PATCH) | esperado: 200 | obtenido: 200 | OK
11. Actualizar con precio invalido | esperado: 400 | obtenido: 400 | OK
12. Actualizar sin token | esperado: 401 | obtenido: 401 | OK
13. Eliminar sin token | esperado: 401 | obtenido: 401 | OK
14. Eliminar producto con token | esperado: 204 | obtenido: 204 | OK
15. Ver producto eliminado | esperado: 404 | obtenido: 404 | OK
16. Escribir con token invalido | esperado: 401 | obtenido: 401 | OK
17. Refrescar token | esperado: 200 | obtenido: 200 | OK
18. Reutilizar refresh ya usado | esperado: 401 | obtenido: 401 | OK
```

## Pruebas que fallaron al principio

1. Actualizar y eliminar un producto recién creado (etapa 2).
   - Esperado: 200 y 204. Obtenido: 404.
   - Causa: la prueba usaba el id 41 fijo, pero MySQL no reinicia el contador de ids al borrar, así que el producto nuevo quedó con el id 42.
   - Corrección: se corrigió la prueba. Ahora toma el id que devuelve la API al crear el producto (prueba 6) y lo usa en las pruebas 9 a 15.

2. Volver a cargar los productos con `python manage.py poblar`.
   - Esperado: productos con id 1 a 40. Obtenido: productos con id 41 a 80.
   - Causa: el mismo contador de ids de MySQL.
   - Corrección: se corrigió la API. El comando `poblar` ahora asigna el id de cada producto, por lo que siempre quedan del 1 al 40.
