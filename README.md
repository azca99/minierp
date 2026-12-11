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


### 2.2. Definición de modelos

Se han implementado las seis entidades definidas en la fase de análisis en los archivos `models.py` de las aplicaciones `core` y `ventas`.

Se han utilizado las claves primarias que genera automáticamente Django y se han establecido las relaciones entre las entidades mediante ForeignKey.

#### Modificación del modelo inicial

Durante la implementación se ha decidido eliminar el atributo nombre de la entidad Estado, ya que resulta redundante al utilizar la opción choices en el campo codigo. Esta opción permite establecer los valores posibles del estado y sus correspondientes denominaciones.

Se ha actualizado el diagrama entidad-relación y el modelo relacional para reflejar dicha modificación.

#### Políticas de borrado

| Relación | Política | Justificación |
|---|---|---|
| Cliente - Pedido | RESTRICT | Impide eliminar clientes con pedidos asociados. |
| Estado - Pedido | RESTRICT | Impide eliminar estados asociados a pedidos. |
| Categoria - Producto | RESTRICT | Impide eliminar categorías con productos asociados. |
| Producto - LineaPedido | RESTRICT | Permite conservar el histórico de ventas. |
| Pedido - LineaPedido | CASCADE | Elimina las líneas asociadas al eliminar su pedido. |

#### Restricciones de integridad

Se han establecido restricciones UNIQUE en los atributos nif de Cliente, sku de Producto, codigo de Estado y nombre de Categoria, evitando así la existencia de registros duplicados en dichos campos.

También se han establecido restricciones CHECK mediante la opción constraints de la clase Meta, garantizando que los precios y las existencias no sean negativos, que las cantidades de las líneas de pedido sean superiores a cero y que los porcentajes de IVA y descuento se encuentren entre 0 y 100.

#### Migraciones

Una vez definidos los modelos, se han generado y aplicado las migraciones mediante los siguientes comandos:

```bash
uv run python manage.py makemigrations
uv run python manage.py migrate
```

Posteriormente, se ha comprobado que todas las migraciones se han aplicado correctamente y que no existen cambios pendientes.

```bash
uv run python manage.py showmigrations
uv run python manage.py makemigrations --check
```

#### Comprobaciones de integridad

Mediante la consola interactiva de Django y su ORM se han realizado distintas operaciones para comprobar el funcionamiento de las restricciones y las políticas de borrado.

##### Restricción UNIQUE

Se comprueba que es posible crear una categoría, pero no introducir otra con el mismo nombre.

![Registro válido](docs/check_unique.png)

![Error de integridad UNIQUE](docs/check_unique_error.png)

##### Restricción CHECK

Se comprueba que una línea de pedido admite cantidades superiores a cero, pero rechaza aquellas que no cumplen esta condición.

![Cantidad válida](docs/check_cantidad_positiva.png)

![Error de integridad CHECK](docs/check_cantidad_positiva_error.png)

##### Política de borrado RESTRICT

Se comprueba que no es posible eliminar un registro maestro cuando existen registros que hacen referencia a él.

![Comprobación RESTRICT](docs/on_delete_restrict.png)

##### Política de borrado CASCADE

Se comprueba que, al eliminar un pedido, también se eliminan sus correspondientes líneas de pedido.

![Comprobación CASCADE](docs/on_delete_cascade.png)


## 3. Panel de administración

### 3.1. Registro de modelos

Se han registrado los seis modelos en los archivos `admin.py` de las aplicaciones `core` y `ventas`, permitiendo realizar operaciones de creación, consulta, modificación y eliminación de registros desde el panel de administración que proporciona Django.

Para acceder al panel se ha creado un superusuario mediante el siguiente comando:

```bash
uv run python manage.py createsuperuser
```

![Panel de administración](docs/admin_inicio.png)

### Personalización del panel

Se ha personalizado la administración de cada entidad mediante clases que heredan de ModelAdmin y el decorador @admin.register.

Para mejorar la visualización y gestión de los registros se han utilizado los siguientes atributos:

- `list_display`: establece los campos que se muestran en el listado.
- `search_fields`: permite realizar búsquedas a través de determinados campos.
- `list_filter`: permite filtrar los registros según determinados criterios.
- `ordering`: establece el orden predeterminado de los registros.

También se ha utilizado la sintaxis de doble guion bajo (`__`) para acceder a atributos de entidades relacionadas mediante claves foráneas.

#### Listado de clientes

![Listado de clientes](docs/admin_clientes.png)

#### Listado de productos

![Listado de productos](docs/admin_productos.png)

### Gestión de líneas de pedido

Para facilitar la creación y modificación de pedidos se ha implementado una clase que hereda de TabularInline, permitiendo gestionar las líneas de pedido desde el propio formulario de Pedido.

Esta funcionalidad aprovecha la relación 1:N existente entre ambas entidades y permite introducir varios productos en un pedido sin necesidad de acceder a formularios independientes.

![Gestión de líneas de pedido](docs/admin_pedido_inline.png)

### Comprobación del funcionamiento

Se han introducido distintos registros de prueba desde el panel de administración para comprobar el funcionamiento de los formularios, las relaciones entre entidades, los buscadores, los filtros y la creación de pedidos con sus correspondientes líneas.

![Listado de pedidos](docs/admin_pedidos.png)

Con ello se finaliza la implementación de la primera versión del MiniERP.


## 4. Instalación y ejecución del proyecto

### 4.1. Clonar el repositorio

```bash
git clone https://github.com/azca99/minierp.git
cd minierp
```

### 4.2. Instalar las dependencias

```bash
uv sync
```

### 4.3. Configurar las variables de entorno

Crear un archivo `.env` a partir del archivo `.env.example` y configurar las variables de entorno correspondientes.

### 4.4. Aplicar las migraciones

```bash
uv run python manage.py migrate
```

### 4.5. Crear un superusuario

```bash
uv run python manage.py createsuperuser
```

### 4.6. Iniciar el servidor

```bash
uv run python manage.py runserver
```

El panel de administración estará disponible en:

http://127.0.0.1:8000/admin/

La base de datos se genera localmente y no se incluye en el repositorio.