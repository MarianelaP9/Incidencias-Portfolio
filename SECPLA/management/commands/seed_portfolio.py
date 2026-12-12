from pathlib import Path
import json, secrets
from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from django.db import transaction
from django.contrib.auth.hashers import check_password
from SECPLA.models import Usuario
from direccion.models import Direccion
from departamento.models import Departamento
from territorial.models import Territorial
from tipo_incidencia.models import TipoIncidencia
from incidencia.models import Incidencia
from encuesta.models import Encuesta
from pregunta.models import Pregunta

class Command(BaseCommand):
    help = 'Carga datos ficticios solo en el PostgreSQL independiente de portafolio.'
    def handle(self, *args, **options):
        db = settings.DATABASES['default']
        if db['NAME'] != 'incidencias_portfolio' or db['HOST'] != '127.0.0.1' or str(db['PORT']) != '55432':
            raise CommandError('No se modificó una base ajena a la demo.')
        path = settings.BASE_DIR / '.local' / 'credenciales-demo.json'
        path.parent.mkdir(exist_ok=True)
        roles = [('secpla', 'SECPLA'), ('direccion', 'Dirección'), ('departamento', 'Departamento'), ('territorial', 'Territorial'), ('cuadrilla', 'Cuadrilla')]
        if path.exists():
            access = json.loads(path.read_text(encoding='utf8'))
        else:
            if Usuario.objects.exists():
                raise CommandError('Base no vacía sin archivo de acceso; no se reinician contraseñas.')
            access = {key: {'email': key + '@incidencias.example.test', 'password': secrets.token_urlsafe(24), 'perfil': role} for key, role in roles}
        with transaction.atomic():
            direction, _ = Direccion.objects.get_or_create(nombre_direccion='DEMO: Servicios', defaults={'nombre_encargado': 'Persona DEMO', 'correo_encargado': 'direccion@incidencias.example.test'})
            department, _ = Departamento.objects.get_or_create(nombre_departamento='DEMO: Mantención', defaults={'encargado_departamento': 'Persona DEMO', 'correo_encargado': 'departamento@incidencias.example.test', 'direccion_departamento': direction})
            users = {}
            for key, role in roles:
                item = access[key]
                user, created = Usuario.objects.get_or_create(correo=item['email'], defaults={'nombre': key.title(), 'apellido': 'DEMO', 'telefono': '000000000', 'perfil': role, 'contraseña': item['password'], 'direccion_asociada': direction, 'departamento_asociado': department})
                if not created and not check_password(item['password'], user.contraseña):
                    raise CommandError('Acceso demo existente distinto: no se sobrescribió.')
                users[key] = user
            Territorial.objects.get_or_create(correo_territorial=access['territorial']['email'], defaults={'nombre_territorial': 'Territorial', 'apellido_territorial': 'DEMO', 'telefono_territorial': '000000000'})
            kind, _ = TipoIncidencia.objects.get_or_create(nombre='DEMO: Iluminación', defaults={'descripcion': 'Categoría ficticia para demostración', 'direccion': direction, 'departamento': department, 'creado_por': users['secpla']})
            for title, state in [('DEMO: Solicitud abierta', 'Abierta'), ('DEMO: Solicitud en proceso', 'En proceso')]:
                Incidencia.objects.get_or_create(nombre_incidencia=title, defaults={'descripcion': 'Ejemplo ficticio, sin dirección ni vecino real.', 'direccion_incidencia': direction, 'departamento_incidencia': department, 'tipo_incidencia': kind, 'territorial_creador': users['territorial'], 'cuadrilla_asignada': users['cuadrilla'], 'ubicacion': 'Sector de demostración sin ubicación real', 'datos_vecino': '', 'estado': state})
            question, _ = Pregunta.objects.get_or_create(nombre_pregunta='Pregunta DEMO: ¿la información ficticia está completa?')
            survey, _ = Encuesta.objects.get_or_create(nombre_encuesta='DEMO: Observación del entorno', defaults={'descripcion_incidente': 'Encuesta académica ficticia.', 'ubicacion': 'Sector ficticio', 'prioridad': 'Normal', 'tipo_incidencia': kind, 'categoria': 'Vigente', 'datos_vecino': ''})
            survey.preguntas.add(question)
        with path.open('w', encoding='utf8') as f:
            json.dump(access, f, indent=2, ensure_ascii=False)
        self.stdout.write('Cinco cuentas y casos ficticios listos. Accesos solo en .local/credenciales-demo.json.')
