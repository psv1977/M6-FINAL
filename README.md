# Biblioteca Pública Digital

Proyecto final del **Módulo 6 - Desarrollo de Aplicaciones Web con Python Django**.

## Descripción del proyecto

**Biblioteca Pública Digital** es una aplicación web desarrollada con Django. El proyecto simula una landing page para una biblioteca pública digital, incorporando funcionalidades de autenticación de usuarios.

La aplicación permite registrar usuarios, iniciar sesión, cerrar sesión y acceder a una vista protegida llamada **Panel lector**, disponible solo para usuarios autenticados.

La interfaz visual fue construida usando **HTML, CSS y JavaScript puros**, integrados dentro del sistema de templates de Django.

## Objetivo

Implementar una aplicación web con Django que incluya:

* Registro de usuario.
* Inicio de sesión.
* Cierre de sesión.
* Vista protegida para usuarios autenticados.
* Templates con herencia.
* Navegación dinámica según el estado de sesión del usuario.
* Uso de formularios de Django.
* Código fuente organizado y documentado.

## Tecnologías utilizadas

* Python
* Django
* HTML
* CSS
* JavaScript
* SQLite

## Estructura general del proyecto

```text
M6-FINAL/
├── biblioteca/
│   ├── static/
│   │   └── biblioteca/
│   │       ├── css/
│   │       │   └── styles.css
│   │       └── js/
│   │           └── main.js
│   ├── templates/
│   │   └── biblioteca/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── registro.html
│   │       └── panel.html
│   ├── forms.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Funcionalidades implementadas

### 1. Landing page pública

Ruta:

```text
/
```

Página principal de la aplicación. Presenta la temática de la biblioteca pública digital y permite acceder al registro o al inicio de sesión.

### 2. Registro de usuario

Ruta:

```text
/registro/
```

Permite crear un nuevo usuario mediante un formulario basado en Django Forms.

El formulario considera:

* Nombre de usuario.
* Contraseña.
* Confirmación de contraseña.

Una vez creado el usuario, este puede iniciar sesión y acceder al panel protegido.

### 3. Inicio de sesión

Ruta:

```text
/login/
```

Permite que un usuario registrado ingrese al sistema usando su nombre de usuario y contraseña.

### 4. Cierre de sesión

Ruta:

```text
/logout/
```

Permite cerrar la sesión del usuario autenticado y regresar a la página de inicio.

### 5. Vista protegida

Ruta:

```text
/panel/
```

Vista privada accesible solo para usuarios autenticados.

Si un usuario no autenticado intenta ingresar directamente a `/panel/`, Django lo redirige automáticamente a la página de login.

## Rutas principales

| Ruta         | Descripción                                |
| ------------ | ------------------------------------------ |
| `/`          | Landing page pública                       |
| `/registro/` | Registro de usuario                        |
| `/login/`    | Inicio de sesión                           |
| `/logout/`   | Cierre de sesión                           |
| `/panel/`    | Vista protegida para usuarios autenticados |
| `/admin/`    | Panel administrativo de Django             |

## Instalación y ejecución del proyecto

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd M6-FINAL
```

### 2. Crear entorno virtual

```bash
python -m venv env
```

### 3. Activar entorno virtual

En Windows PowerShell:

```bash
env\Scripts\Activate.ps1
```

En CMD:

```bash
env\Scripts\activate
```

En Git Bash:

```bash
source env/Scripts/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Ejecutar migraciones

```bash
python manage.py migrate
```

Este comando crea las tablas necesarias para usuarios, sesiones, permisos y administración de Django.

### 6. Ejecutar servidor local

```bash
python manage.py runserver
```

### 7. Abrir la aplicación en el navegador

```text
http://127.0.0.1:8000/
```

## Usuario de prueba

Se puede crear un usuario desde la ruta:

```text
http://127.0.0.1:8000/registro/
```

Ejemplo de usuario para pruebas:

```text
Usuario: lector_demo
Contraseña: DemoBiblioteca12345
```

También se puede crear un superusuario para acceder al panel administrativo de Django:

```bash
python manage.py createsuperuser
```

Luego se puede ingresar a:

```text
http://127.0.0.1:8000/admin/
```

## Evidencias sugeridas para la entrega

Para documentar el funcionamiento del proyecto, se recomienda incluir capturas de pantalla de:

1. Página principal de la Biblioteca Pública Digital.
2. Formulario de registro de usuario.
3. Inicio de sesión.
4. Acceso al panel protegido.
5. Cierre de sesión.
6. Redirección al login al intentar acceder a `/panel/` sin estar autenticado.

Las capturas pueden guardarse en una carpeta llamada:

```text
evidencias/
```

Ejemplo:

```text
evidencias/
├── 01_landing.png
├── 02_registro_usuario.png
├── 03_login.png
├── 04_panel_protegido.png
└── 05_redireccion_login.png
```

## Cumplimiento de la tarea

| Requisito           | Implementación                                                                |
| ------------------- | ----------------------------------------------------------------------------- |
| Login               | Implementado mediante formulario de autenticación de Django                   |
| Logout              | Implementado mediante cierre de sesión desde la aplicación                    |
| Registro de usuario | Implementado con formulario basado en `UserCreationForm`                      |
| Vista protegida     | Implementada con `login_required` en la vista `/panel/`                       |
| Templates           | Uso de `base.html` y herencia de templates                                    |
| Navegación          | Menú dinámico según si el usuario está autenticado o no                       |
| Formularios         | Uso de Django Forms para registro e inicio de sesión                          |
| Rutas               | Definidas en `urls.py` del proyecto y de la aplicación                        |
| README              | Incluye pasos de ejecución, rutas principales, usuario de prueba y evidencias |

## Mejoras futuras

* Recuperación de contraseña mediante correo electrónico.
* Catálogo real de libros.
* Sistema de reservas de libros.
* Perfil personalizado del lector.
* Administración de libros desde una vista protegida.
* Buscador de libros por título, autor o categoría.

## Autor

Proyecto desarrollado como entrega final del Módulo 6 del bootcamp de Desarrollo Web con Python Django.

