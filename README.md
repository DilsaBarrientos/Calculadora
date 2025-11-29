# Mini Calculadora Web con Flask y Docker

Este proyecto implementa una calculadora web utilizando Python Flask en
el backend, una página HTML sencilla como interfaz de usuario y Docker
para facilitar el despliegue en cualquier entorno. La aplicación expone
un endpoint HTTP llamado `/operar` que permite ejecutar operaciones
aritméticas mediante parámetros enviados por URL o herramientas como
Insomnia.

## Descripción del proyecto

La aplicación permite realizar: - Suma - Resta - Multiplicación -
División (con validación para evitar división entre cero)

Incluye: - Backend en Flask - Landing page con HTML, CSS y JavaScript -
Contenedor Docker - Imagen publicada en Docker Hub

## Estructura del proyecto

    calculadora/
    │── app.py
    │── Dockerfile
    │── requirements.txt
    │── templates/
    │     └── index.html
    └── README.md

## Ejecutar el proyecto localmente (sin Docker)

Requisitos: - Python 3.10 o superior - pip

Instalar dependencias:

    pip install -r requirements.txt

Ejecutar:

    python app.py

Abrir en el navegador:

    http://localhost:3000

## Ejecutar desde Docker Hub

1.  Descargar la imagen:

```{=html}
<!-- -->
```
    docker pull dbarrientosc/calculadora-docker:v2

2.  Ejecutar el contenedor:

```{=html}
<!-- -->
```
    docker run -d -p 3000:3000 dbarrientosc/calculadora-docker:v2

Abrir en el navegador:

    http://localhost:3000

## Construir y ejecutar con Docker (local)

1.  Construir la imagen:

```{=html}
<!-- -->
```
    docker build -t calculadora-docker:v2 .

2.  Ejecutar:

```{=html}
<!-- -->
```
    docker run -d -p 3000:3000 calculadora-docker:v2

## Actualizar versión en Docker Hub

    docker build -t calculadora-docker:v3 .
    docker tag calculadora-docker:v3 dbarrientosc/calculadora-docker:v3
    docker push dbarrientosc/calculadora-docker:v3

## Endpoint disponible

### `/operar`

Recibe parámetros por query string.

Formato:

    GET /operar?x=NUM&y=NUM&op=OPERACION

Operaciones válidas: - suma - resta - mul - div

## Ejemplos de prueba para Insomnia o navegador

### Suma

    GET http://localhost:3000/operar?x=10&y=5&op=suma

Respuesta:

``` json
{ "resultado": 15 }
```

### Resta

    GET http://localhost:3000/operar?x=20&y=7&op=resta

### Multiplicación

    GET http://localhost:3000/operar?x=6&y=8&op=mul

### División

    GET http://localhost:3000/operar?x=50&y=10&op=div

### Error: División entre cero

    GET http://localhost:3000/operar?x=10&y=0&op=div

Respuesta esperada:

``` json
{ "error": "No se puede dividir entre 0" }
```

## Tecnologías utilizadas

-   Python Flask
-   HTML, CSS, JavaScript
-   Docker
-   Docker Hub
