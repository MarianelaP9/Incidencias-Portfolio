# Verificación de Incidencias Portfolio

Fuente: RAR proporcionado por la usuaria, SHA-256 `719e4c592e2ac4c8e63665f06b4c149eabbad7c02365f1c3432b371596207e85`. Se validaron las rutas del archivo antes de extraerlo en una carpeta nueva. Sus 210 archivos de fuente relevantes coinciden con la carpeta local anterior; el RAR y los originales se conservan intactos.

## Cambios necesarios

- Configuración propia con secretos generados en archivos ignorados y PostgreSQL independiente, puerto 55432.
- Contraseñas hasheadas, renovación e invalidación de sesión, verificación de cuentas activas y rol del servidor.
- Recuperación sin almacenar la contraseña generada en su historial; cierre de sesión real desde los enlaces existentes.
- Recursos institucionales y adjuntos originales retirados; icono neutral y contexto académico colectivo.
- Referencias de plantillas normalizadas para Linux, sin cambiar su diseño ni CSS; zona horaria canónica America/Santiago, equivalente al alias heredado Chile/Continental ausente en el runner.
- Django 5.2.4 a 5.2.20 LTS, psycopg2-binary 2.9.10 a 2.9.13 para compatibilidad con Python actual, Pillow 12.0.0 a 13.0.0 y sqlparse 0.5.3 a 0.6.1 para corregir avisos vigentes. Las versiones se fijan en requirements.txt. [Django LTS](https://www.djangoproject.com/download/) · [Aviso Pillow](https://osv.dev/vulnerability/GHSA-22hg-r758-rrw9).

## Resultados locales

Django check aprobado, migraciones aplicadas exclusivamente en la base de esta copia y sin migraciones pendientes. **13 pruebas aprobadas** sobre PostgreSQL real: cinco perfiles, contraseñas, rechazos de acceso, rol manipulado, bloqueo, cierre de sesión, contrato JSON de catálogo, CSRF, privacidad de recuperación y estados/relaciones de incidencias. Incluye validación Django de imágenes válidas e inválidas tras actualizar Pillow.

Consulta OSV de los seis paquetes de ejecución fijados: sin avisos para las versiones elegidas en esta revisión. No incluye una garantía sobre vulnerabilidades futuras ni todos los paquetes de herramientas.

**17 pasos de navegador aprobados** sobre la aplicación real en Edge: inicio neutral, login y panel de cada rol, catálogo autenticado, cierre de sesión y una captura en viewport móvil. No se usó un backend simulado ni se permitieron solicitudes a servicios externos. **CI aprobado en Ubuntu**: [ejecución 49034577644](https://github.com/MarianelaP9/Incidencias-Portfolio/actions/runs/49034577644), código `2cfd00e`. Se verificaron instalación fijada, consulta de seis dependencias sin avisos, Gitleaks sin hallazgos, migraciones en base vacía, semillas idempotentes, Django check, 13 pruebas y 17 pasos de navegador en Chromium. La portada también comprueba que todas sus imágenes cargan: se conserva íntegra la ilustración genérica original y se sustituye únicamente la identidad institucional. Las capturas y JSON de resultados están disponibles como artefacto temporal del run; también se guardaron privadamente. Los cambios posteriores son documentales.

## Alcance

Las capturas muestran exclusivamente cuentas y registros ficticios. Los recorridos verifican acceso y paneles originales de cinco roles, catálogo autenticado, salida y captura en un viewport móvil. La captura móvil no certifica usabilidad completa ni ausencia de desplazamiento horizontal del diseño original. No se auditó exhaustivamente cada formulario, transición, autorización por objeto ni formato multimedia; se preservan esas funcionalidades y sus límites como proyecto académico.

No se modificaron servidores, credenciales, bases ni repositorios del equipo. No hay despliegue externo. Los manifiestos de integridad, detalle por archivo y reportes de secretos se conservan privadamente.
