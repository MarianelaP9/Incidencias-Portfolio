# Incidencias · Portafolio

Proyecto académico colaborativo en **Django, PostgreSQL, HTML y CSS** para registrar incidencias y coordinar su atención entre planificación, direcciones, departamentos, territoriales y cuadrillas. Esta edición conserva las pantallas y funcionalidades del proyecto entregado en el RAR, con una demostración local independiente y datos ficticios.

Marianela Pareja participa como integrante del equipo; el proyecto no se presenta como autoría individual. [Créditos y procedencia](CREDITS.md).

## Funcionalidades del proyecto

- Acceso por cinco perfiles: SECPLA, Dirección, Departamento, Territorial y Cuadrilla.
- Gestión de usuarios, direcciones, departamentos, territoriales y tipos de incidencia.
- Registro de incidencias con prioridad, asignación y seguimiento de estados.
- Encuestas, preguntas y casos relacionados con la atención de incidencias.
- Soporte original para imágenes, audio y video almacenados localmente.
- Paneles por rol, solicitudes de recuperación y administración de cuentas.

## Capturas reales

Las siguientes pantallas pertenecen a la aplicación original adaptada, ejecutada contra el PostgreSQL independiente con cuentas y registros DEMO:

![Inicio con identidad neutral](docs/capturas/inicio.png)
![Panel de planificación](docs/capturas/secpla.png)
![Panel territorial](docs/capturas/territorial.png)

[Dirección](docs/capturas/direccion.png) · [Departamento](docs/capturas/departamento.png) · [Cuadrilla](docs/capturas/cuadrilla.png).

## Tecnologías y arquitectura

Django 5.2 LTS, Python, PostgreSQL, plantillas Django, HTML/CSS y Pillow. Se mantienen los modelos, migraciones y módulos por área del proyecto académico. La aplicación valida sesión y rol del servidor; las contraseñas de la demo se almacenan como hashes de Django. Docker Compose administra únicamente una base nueva de esta copia.

## Instalación y ejecución local

Requisitos: Python 3.11 o posterior, Docker con Compose y Git. Se verificó con Python 3.14. No se utiliza ninguna base del equipo.

```sh
git clone https://github.com/MarianelaP9/Incidencias-Portfolio.git
cd Incidencias-Portfolio
python -m venv .venv
```

Activar el entorno en PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux/macOS: `source .venv/bin/activate`. Si no activa el entorno en Windows, use `.venv\Scripts\python.exe` en lugar de `python`. Luego:

```sh
python -m pip install -r requirements.txt
python scripts/init_demo.py
docker compose up -d --wait
python manage.py migrate
python manage.py seed_portfolio
python manage.py runserver 127.0.0.1:5500
```

Abrir **http://127.0.0.1:5500**. El inicio permite elegir el perfil. Las cinco cuentas ficticias y sus contraseñas aleatorias están en **`.local/credenciales-demo.json`**, ignorado por Git. Ejemplo de correo: `secpla@incidencias.example.test`. No hay contraseñas compartidas en el código ni en el README.

La configuración se genera en `.env`, también ignorado. La base usa el nombre/usuario `incidencias_portfolio` y el puerto de loopback **55432**, separados de los proyectos originales. El comando de semillas es idempotente y no reinicia contraseñas ni elimina registros existentes. Los archivos que cargue en la demo se guardan en `.local/media`.

Detener el servidor con Ctrl+C y la base con `docker compose down`, conservando el volumen. No se requieren servicios externos ni despliegues.

## Verificación

**Actions aprobado:** 13 pruebas sobre PostgreSQL y 17 pasos de navegador; migraciones, Django check, revisión de dependencias y Gitleaks aprobados.

```sh
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test portfolio_tests --noinput
python scripts/audit_dependencies.py
```

Pruebas de navegador, con el servidor local iniciado:

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python scripts/browser_smoke.py
```

En Windows el comprobador usa Edge instalado; en CI utiliza Chromium. Verifica acceso real por rol, contrato del catálogo, cierre de sesión y capturas con datos ficticios. [Resultados y alcance](docs/VERIFICACION.md) · [GitHub Actions](https://github.com/MarianelaP9/Incidencias-Portfolio/actions).

## Seguridad y preservación

Se excluyeron credenciales, instrucciones de cuentas originales, archivos subidos, cachés y recursos institucionales del RAR. El logo y su atribución institucional se sustituyeron por una identidad neutral con autorización del equipo; se mantienen los estilos y distribución. También se ajustaron referencias de plantillas para sistemas sensibles a mayúsculas.

La copia refuerza el almacenamiento de contraseñas, la sesión, los accesos por rol y la privacidad del registro de recuperación. Se actualizaron únicamente dependencias necesarias para seguridad y compatibilidad. El [informe de verificación](docs/VERIFICACION.md) distingue los escenarios comprobados de las funcionalidades conservadas sin prueba exhaustiva.

Es una demostración académica local: no cargue datos reales ni la utilice como servicio de producción. [Contrato de acceso](docs/CONTRATO-LOCAL.md).
