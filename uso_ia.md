# Uso de IA

Herramienta usada: Claude (Claude Code), como copiloto.

## Parte 1: Registro de consultas

### Consulta 1: Configuración inicial del proyecto

- Prompt: "Ayúdame a terminar los pasos de la guía: modelo de productos para una ferretería, comando para poblar la BD con 40 productos e instalar DRF y simplejwt."
- Respuesta: creó el modelo `Producto` (nombre, categoría, precio, stock), lo registró en el admin, hizo el comando `poblar` y configuró `INSTALLED_APPS` y `REST_FRAMEWORK`.
- Qué usé o modifiqué: usé los mismos productos de mi evaluación anterior. Le pedí que no dejara comentarios en el código.

### Consulta 2: Front end del catálogo

- Prompt: "Haz un front end sencillo y minimalista para ver el catálogo."
- Respuesta: hizo una página con el listado, buscador, filtro por categoría y una página de detalle.
- Qué usé o modifiqué: después le pedí que simplificara el código y el CSS porque se veía muy avanzado para mi nivel.

### Consulta 3: Cambiar la base de datos a MySQL

- Prompt: "Ya no vamos a usar SQLite, cambia el proyecto a MySQL."
- Respuesta: instaló `mysqlclient` y `python-dotenv`, dejó los datos de conexión en un archivo `.env` y creó la base `catalogo_es4`.
- Qué usé o modifiqué: Django no aceptaba mi MariaDB porque en la configuración tenía una versión falsa (8.0.47). Comenté esa línea en `/etc/my.cnf.d/server.cnf` y reinicié el servicio. También le pedí borrar todo lo que quedaba de SQLite.

### Consulta 4: Endpoints de lectura (etapa 1)

- Prompt: "Haz la etapa 1: serializer y los GET de listado y detalle."
- Respuesta: creó `ProductoSerializer` con validaciones (nombre de al menos 3 letras y sin repetir, precio mayor a 0) y un ViewSet de solo lectura con router en `/api/productos/`.
- Qué usé o modifiqué: lo usé como estaba y revisé que el detalle inexistente diera 404.

### Consulta 5: Endpoints de escritura (etapa 2)

- Prompt: "Haz la etapa 2: crear, actualizar y eliminar productos."
- Respuesta: cambió el ViewSet a `ModelViewSet` para tener POST, PUT, PATCH y DELETE.
- Qué usé o modifiqué: al probar, el comando `poblar` dejaba los productos con id 41 a 80, así que se cambió para que asigne los ids del 1 al 40. También le pedí que los mensajes de error salieran en español (`LANGUAGE_CODE = 'es'`).

### Consulta 6: Recomendaciones de seguridad para JWT (etapa 3)

- Prompt: "Dame recomendaciones de seguridad para la autenticación JWT: expiración y refresco de tokens, permisos por método y manejo de errores."
- Respuesta y validación con la documentación oficial:
  - Token de acceso de 15 minutos y refresh de 1 día (simplejwt trae 5 minutos por defecto). Aplicada.
  - Rotar el refresh y mandar el anterior a lista negra. Aplicada (`ROTATE_REFRESH_TOKENS`, `BLACKLIST_AFTER_ROTATION` y la app `token_blacklist`).
  - Lectura pública y escritura solo para administradores. Aplicada en `get_permissions` del ViewSet.
  - Sacar el `SECRET_KEY` del código, porque simplejwt firma los tokens con esa clave. Aplicada, ahora está en `.env`.
  - Limitar peticiones por minuto para evitar fuerza bruta en `/api/token/`. Aplicada (throttling de DRF).
  - `DEBUG = False` y HTTPS. No aplicada, porque es para producción y el proyecto corre en local.
- Qué usé o modifiqué: revisé cada una en la documentación de simplejwt, DRF y Django antes de aplicarla.

### Consulta 7: Colección de pruebas (etapa 4)

- Prompt: "Genera una colección de pruebas con curl para mi API en /api/productos/ con JWT en /api/token/. Que cubra listado, detalle existente y que no existe, crear válido e inválido, actualizar, eliminar y escribir sin token, con el código esperado de cada una."
- Respuesta: generó `coleccion_pruebas.sh` con 18 pruebas que muestran el código esperado y el obtenido.
- Pruebas que fallaron al principio: en la etapa 2 la prueba de actualizar y eliminar usaba el id 41 fijo y daba 404, porque el producto creado tenía el id 42. Se corrigió para usar el id que devuelve la API al crear. El detalle está en `pruebas_api.md`.

### Consulta 8: Mejorar el front end

- Prompt: "Mejora el front end con una página de inicio y fotos de cada producto, con un estilo parecido al de mi evaluación 3."
- Respuesta: hizo una página de inicio con portada, categorías, productos destacados y una sección que explica la API. Agregó el campo `imagen` al modelo, una foto para cada uno de los 40 productos y una imagen por defecto para los productos nuevos.
- Qué usé o modifiqué: usé las fotos de mi evaluación anterior, copiadas a este proyecto, y se les borró la marca de agua de otras tiendas. Le pedí que no conectara las dos evaluaciones, solo que el diseño fuera parecido.

## Parte 2: Explicación del proceso

Primero que nada le pedi que me ayudara a orientarme mejor en las intrucciones de la guia de la evaluacion 4, con eso tambien le dije que me ayudara a organizar las partes para hacer entre los 4 a 5 commits.
por el simple hecho de que normalmente me pierdo mucho y tiendo a confundirme demasiado por mi mismo, asique le pedi estas cosas para ir bien y sin errores aunque solo hacia caso a la ia por lo que igualmente hubieron algunos conceptos en los cuales no entendi del todo, aun asi le pedia que fuera explicandome los cambios que le pedia como los frondend, el cambio de base de datos de sqlite a mysql, etc.
Tambien le pedia ayuda en entender y como aplicar los conceptos enseñados en clases cuando se me olviadaban para verlos mejor tal como el JWT que al principio se me habia olvidado y por ende se me complico aplicarlo al codigo, pero con la ia ya me quedo claro mas o menos que es tipo una forma de iniciar sesion poniendo solo una vez el usuario y contraseña para que te den un token que seria como una identificacion con el cual despues no seria necesario volver a poner el usuario ni la contraseña , o es por lo que entendi
