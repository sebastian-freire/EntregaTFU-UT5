# Truck & Roll - 

## Casos de uso implementados

Para este trabajo se decidieron implementar los dos casos de uso planteados en la UT4:
- Registro de pedido: permite ver la lista de todos los productos, seleccionarlos y pagar el mismo (simulación). También se añadió la funcionalidad para cambiar los pedidos de estado.
- Modificación de pedido: da la oportunidad de cambiar productos en un pedido, habilitando volver a pagar.

## Desarrollo de la API Rest
Para crear nuestra API nos decidimos por utilizar Python. Con ayuda del uso de inteligencia artificial logramos programar con mayor eficiencia, priorizando enfocarnos en los patrones más que en la programación en sí. 

Para este trabajo utilizamos el patrón Repository, permitiéndonos así separar la lógica de acceso a datos de la lógica de negocio. Esto estructura el programa de tal forma que quienes gestionan la creación, edición y búsqueda de datos no necesiten conocer los detalles técnicos de los mismos.

También aplicamos el patrón Facade para el método `realizarPedido` en `pedido_service`. El cliente solo elige qué productos quiere y este interactúa con todos los componentes necesarios para que todo lo que tiene que suceder a partir de un pedido tenga lugar: generar un id, actualizar el stock, guardarlo en la base de datos, etc.

Por último, también se aplican los principios SOLID:
Single responsibility: cada clase debe tener una, y solo una, razón para cambiar 
Open/Closed: es fácilmente extensible para modificaciones futuras
Liskov Substitution: los objetos pueden sustituirse por sus subclases sin alterar el funcionamiento del programa
Dependency  Inversion: los módulos de alto nivel no deben depender de módulos de bajo nivel; ambos deben depender de abstracciones. 

## Instalación de dependencias

Primero se deberá correr el siguiente comando en una terminal, este permite la instalación de las librerías y dependencias que el proyecto necesita para su correcto funcionamiento:

```bash
pip install -r requirements
```
## Ejecucíon de la API

Primero que nada pondremos en ejecución a la API en el puerto 8000 con el siguiente comando en terminal:

```bash
uvicorn main:app --reload --port 8000
```

Si todo esta bien, la API queda corriendo en:

```text
http://127.0.0.1:8000
```

## Prueba de endpoints

Para poder testear las funcionalidades iremos al archivo request.http  a la altura del main. Este utiliza REST CLIENT, permitiendonos hacer consulyas http a los endpoints planteados en la tarea. 

En VS Code, instalar la extension:

```text
REST Client
```

Al abrir este archivo podemos ver como plantea la dirección a la cual hacer consultas al igual que un listado de request y el endpoint al que acceden. Para poder probar los mismos se deberá hacer click en "Send Request" por encima de la consulta deseada.

Con el servidor levantado, se pueden probar estas acciones:

- crear pedido
- consultar pedido por id
- pagar pedido
- editar pedido
- pagar diferencia
- avanzar estado de cocina
- cancelar pedido

Hay que tener en cuenta las reglas de estado. Por ejemplo, no todos los pedidos se pueden editar o cancelar en cualquier momento. La API valida esas reglas y devuelve error si la accion no corresponde.

## Algunos ejemplos:

### 4. Consultar productos

```http
GET {{baseUrl}}/productos
```

Esto devuelve el catalogo de productos disponibles.

### 5. Crear un pedido

La usat la request `Crear pedido` se manda un JSON con cliente y productos. Al crearse el pedido, la API devuelve un `idPedido`, valioso para las siguientes pruebas.

### 6. Cambiar la variable pedidoId

En la parte superior de `requests.http` podemos ver la variable:

```http
@pedidoId = 1
```

Este valor podemos cambiarlo a nuestra conveniencia .