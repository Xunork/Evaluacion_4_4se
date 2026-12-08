#!/bin/bash

URL="http://localhost:8000/api"
USUARIO="admin"
CLAVE="admin123"
RESPUESTA=$(mktemp)

probar() {
    nombre=$1
    esperado=$2
    shift 2
    obtenido=$(curl -s -o "$RESPUESTA" -w "%{http_code}" "$@")
    if [ "$obtenido" = "$esperado" ]; then
        resultado="OK"
    else
        resultado="FALLA"
    fi
    echo "$nombre | esperado: $esperado | obtenido: $obtenido | $resultado"
}

echo "Probando la API en $URL"
echo

probar "1. Obtener token (superusuario)" 200 -X POST "$URL/token/" \
    -H "Content-Type: application/json" \
    -d "{\"username\": \"$USUARIO\", \"password\": \"$CLAVE\"}"
ACCESS=$(sed -E 's/.*"access":"([^"]+)".*/\1/' "$RESPUESTA")
REFRESH=$(sed -E 's/.*"refresh":"([^"]+)".*/\1/' "$RESPUESTA")

probar "2. Obtener token con clave incorrecta" 401 -X POST "$URL/token/" \
    -H "Content-Type: application/json" \
    -d "{\"username\": \"$USUARIO\", \"password\": \"clave-mala\"}"

probar "3. Listado de productos" 200 "$URL/productos/"

probar "4. Detalle de producto existente" 200 "$URL/productos/1/"

probar "5. Detalle de producto inexistente" 404 "$URL/productos/9999/"

probar "6. Crear producto valido con token" 201 -X POST "$URL/productos/" \
    -H "Authorization: Bearer $ACCESS" \
    -H "Content-Type: application/json" \
    -d '{"nombre": "Escalera de aluminio 5 peldanos", "categoria": "Herramientas", "precio": 39990, "stock": 6}'
ID=$(sed -E 's/.*"id":([0-9]+).*/\1/' "$RESPUESTA")

probar "7. Crear producto invalido con token" 400 -X POST "$URL/productos/" \
    -H "Authorization: Bearer $ACCESS" \
    -H "Content-Type: application/json" \
    -d '{"nombre": "ab", "categoria": "Juguetes", "precio": 0, "stock": -1}'

probar "8. Crear producto sin token" 401 -X POST "$URL/productos/" \
    -H "Content-Type: application/json" \
    -d '{"nombre": "Producto sin token", "categoria": "Pinturas", "precio": 1990, "stock": 5}'

probar "9. Actualizar producto completo (PUT)" 200 -X PUT "$URL/productos/$ID/" \
    -H "Authorization: Bearer $ACCESS" \
    -H "Content-Type: application/json" \
    -d '{"nombre": "Escalera de aluminio 6 peldanos", "categoria": "Herramientas", "precio": 44990, "stock": 4}'

probar "10. Actualizar solo el stock (PATCH)" 200 -X PATCH "$URL/productos/$ID/" \
    -H "Authorization: Bearer $ACCESS" \
    -H "Content-Type: application/json" \
    -d '{"stock": 10}'

probar "11. Actualizar con precio invalido" 400 -X PATCH "$URL/productos/$ID/" \
    -H "Authorization: Bearer $ACCESS" \
    -H "Content-Type: application/json" \
    -d '{"precio": 0}'

probar "12. Actualizar sin token" 401 -X PATCH "$URL/productos/$ID/" \
    -H "Content-Type: application/json" \
    -d '{"stock": 1}'

probar "13. Eliminar sin token" 401 -X DELETE "$URL/productos/$ID/"

probar "14. Eliminar producto con token" 204 -X DELETE "$URL/productos/$ID/" \
    -H "Authorization: Bearer $ACCESS"

probar "15. Ver producto eliminado" 404 "$URL/productos/$ID/"

probar "16. Escribir con token invalido" 401 -X POST "$URL/productos/" \
    -H "Authorization: Bearer token-falso" \
    -H "Content-Type: application/json" \
    -d '{"nombre": "Token falso", "categoria": "Pinturas", "precio": 1990, "stock": 5}'

probar "17. Refrescar token" 200 -X POST "$URL/token/refresh/" \
    -H "Content-Type: application/json" \
    -d "{\"refresh\": \"$REFRESH\"}"

probar "18. Reutilizar refresh ya usado" 401 -X POST "$URL/token/refresh/" \
    -H "Content-Type: application/json" \
    -d "{\"refresh\": \"$REFRESH\"}"

rm -f "$RESPUESTA"
