# MiniERP

Actividad de aprendizaje de la primera evaluación de Sistemas de Gestión Empresarial. El proyecto es un pequeño ERP creado a través de Django que permite gestionar clientes, productos y pedidos a través de un panel de administración.

## Fase 1. Análisis y modelado de datos

### 1.1. Justificación del modelo de datos

El modelo de datos está compuesto por seis entidades, clasificadas en datos maestros y transaccionales.

#### Datos maestros

Son aquellos datos relativamente estables que sirven como referencia para las operaciones de la empresa.

- **Cliente:** almacena los datos personales, fiscales y de contacto de los clientes, así como su fecha de alta y si se encuentran activos.
- **Producto:** recoge la información de los productos del catálogo, incluyendo su SKU, nombre, descripción, categoría, precio base, IVA, stock y disponibilidad en el catálogo.
- **Estado:** recoge los posibles estados de un pedido (BORRADOR, CONFIRMADO, FACTURADO y COBRADO) y una descripción de estos.
- **Categoria:** permite clasificar y organizar los productos del catálogo.

#### Datos transaccionales

Son aquellos datos que se generan como resultado de las operaciones comerciales de la empresa.

- **Pedido:** almacena la información general de cada pedido, como el cliente, la fecha, el estado, el importe total y las posibles observaciones.
- **LineaPedido:** recoge los productos que forman parte de un pedido, así como la cantidad, el precio, el IVA y el descuento aplicados.

#### Relaciones y cardinalidades

| Entidades | Cardinalidad | Justificación |
|---|---|---|
| Cliente - Pedido | 1:N | Un cliente puede realizar varios pedidos, pero cada pedido pertenece a un único cliente. |
| Estado - Pedido | 1:N | Un estado puede estar asociado a varios pedidos, pero cada pedido tiene un único estado en cada momento. |
| Categoria - Producto | 1:N | Una categoría puede contener varios productos, pero cada producto pertenece a una única categoría. |
| Pedido - LineaPedido | 1:N | Un pedido puede contener varias líneas, pero cada línea pertenece a un único pedido. |
| Producto - LineaPedido | 1:N | Un producto puede aparecer en distintas líneas de pedido, pero cada línea hace referencia a un único producto. |

La separación entre Pedido y LineaPedido permite almacenar varios productos en un mismo pedido sin duplicar la información general de este. Además, almacenar el precio y el IVA aplicados en cada línea permite conservar el histórico de las ventas, aunque posteriormente se modifiquen los datos del producto en el catálogo.

#### Ampliación del modelo

Respecto al modelo propuesto inicialmente, se incorpora la entidad Categoria para facilitar la organización del catálogo. También se añaden atributos que permiten consultar las existencias de los productos, aplicar descuentos, registrar observaciones y desactivar clientes o productos sin eliminar sus registros históricos.


### 1.2. Diagrama entidad-relación

Para representar gráficamente el modelo de datos se ha utilizado yEd, empleando rectángulos para las entidades, óvalos para los atributos y rombos para las relaciones.

![Diagrama entidad-relación](docs/modelo_er.jpg)

#### Criterios de representación

- Las claves primarias se identifican mediante el símbolo `#`.
- Las claves foráneas se identifican mediante el símbolo `-`.
- Las cardinalidades indican el número mínimo y máximo de instancias
  de una entidad que pueden relacionarse con una instancia de la otra.

Aunque en un modelo entidad-relación conceptual no es necesario representar explícitamente las claves foráneas, ya que las relaciones
entre entidades recogen esta información, se han incluido para facilitar la posterior implementación del modelo en la base de datos.

Se ha establecido una cardinalidad mínima de cero líneas por pedido, puesto que un pedido en estado BORRADOR puede crearse antes de incorporar los productos que lo componen.


## Fase 2. Implementación en Django

### 2.1. Estructura del proyecto

Para el desarrollo del MiniERP se ha utilizado Python 3.14.3 y Django 6.1.4, empleando UV como gestor de dependencias y del entorno virtual.

Se ha creado un proyecto Django denominado `minierp` y dos aplicaciones para organizar los modelos según su naturaleza:

- **core:** destinada a los datos maestros (Cliente, Producto, Estado y Categoria).
- **ventas:** destinada a los datos transaccionales (Pedido y LineaPedido).

Ambas aplicaciones se han registrado en el apartado `INSTALLED_APPS` del archivo `settings.py`.

#### Estructura de directorios

```text
minierp/
├── core/
│   ├── admin.py
│   └── models.py
├── ventas/
│   ├── admin.py
│   └── models.py
├── minierp/
│   ├── settings.py
│   └── urls.py
├── docs/
├── .env.example
├── .gitignore
├── .python-version
├── manage.py
├── pyproject.toml
├── uv.lock
└── README.md
```

#### Configuración del proyecto

- Base de datos SQLite.
- Idioma español y zona horaria Atlantic/Canary.
- Configuración de las variables SECRET_KEY y DEBUG mediante un archivo `.env`, utilizando la librería python-decouple.
- Archivo .env.example con la estructura del archivo .env funcional.
- Configuración del archivo `.gitignore` para excluir el entorno virtual, la base de datos local y el archivo de variables de entorno.

#### Comprobación del funcionamiento

Se han realizado las migraciones iniciales y se ha iniciado el servidor de desarrollo mediante los siguientes comandos:

```bash
uv run python manage.py migrate
uv run python manage.py runserver
```

Se comprueba que Django funciona correctamente accediendo a http://127.0.0.1:8000/.

![Comprobación del funcionamiento de Django](docs/django_inicio.png)