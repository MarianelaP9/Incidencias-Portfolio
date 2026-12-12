import secrets
from django.test import TestCase, Client
from django.contrib.auth.hashers import check_password
from SECPLA.models import Usuario, RecuperacionIntento
from direccion.models import Direccion
from departamento.models import Departamento
from tipo_incidencia.models import TipoIncidencia
from incidencia.models import Incidencia

class DemoSecurityTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.secret = secrets.token_urlsafe(24)
        cls.direction = Direccion.objects.create(nombre_direccion='DEMO', nombre_encargado='Persona ficticia', correo_encargado='direccion@example.test')
        cls.department = Departamento.objects.create(nombre_departamento='DEMO', encargado_departamento='Persona ficticia', correo_encargado='departamento@example.test', direccion_departamento=cls.direction)
        cls.users = {}
        for key, role in [('secpla','SECPLA'),('direccion','Dirección'),('departamento','Departamento'),('territorial','Territorial'),('cuadrilla','Cuadrilla')]:
            cls.users[key] = Usuario.objects.create(nombre=key, apellido='DEMO', correo=key+'@example.test', telefono='', perfil=role, contraseña=cls.secret, direccion_asociada=cls.direction, departamento_asociado=cls.department)
    def sign_in(self, key='secpla'):
        response = self.client.post('/secpla/login/'+key+'/', {'correo':key+'@example.test','contraseña':self.secret})
        self.assertEqual(response.status_code,302)
        return response
    def test_passwords_are_hashed_and_not_double_hashed(self):
        user = self.users['secpla']; old = user.contraseña
        self.assertNotEqual(old,self.secret); self.assertTrue(check_password(self.secret,old))
        user.telefono='000000000'; user.save(); self.assertEqual(old,Usuario.objects.get(pk=user.pk).contraseña)
    def test_all_five_roles_login_and_open_the_original_dashboard(self):
        for key in self.users:
            with self.subTest(role=key):
                self.client.logout(); response=self.sign_in(key)
                self.assertEqual(self.client.get(response.url).status_code,200)
    def test_wrong_password_does_not_create_a_session(self):
        response=self.client.post('/secpla/login/secpla/',{'correo':'secpla@example.test','contraseña':secrets.token_urlsafe(24)})
        self.assertEqual(response.status_code,200); self.assertNotIn('usuario_id',self.client.session)
    def test_anonymous_access_to_admin_and_catalog_is_denied(self):
        for url in ['/secpla/crear_usuario/','/secpla/ver_usuario/','/secpla/api/departamentos_por_direccion/1/']:
            self.assertEqual(self.client.get(url).status_code,302)
    def test_territorial_cannot_open_administration_or_change_another_password(self):
        self.sign_in('territorial'); user=self.users['secpla']; old=user.contraseña
        self.assertEqual(self.client.get('/secpla/crear_usuario/').status_code,403)
        self.assertEqual(self.client.post('/secpla/cambiar_contraseña/'+str(user.pk)+'/',{'nueva_contraseña':'discard','confirmar_contraseña':'discard'}).status_code,403)
        self.assertEqual(Usuario.objects.get(pk=user.pk).contraseña,old)
    def test_session_role_cannot_override_the_server_profile(self):
        self.sign_in('territorial'); session=self.client.session; session['perfil']='SECPLA'; session.save()
        self.assertEqual(self.client.get('/secpla/crear_usuario/').status_code,302)
        self.assertNotIn('usuario_id',self.client.session)
    def test_disabled_account_loses_access(self):
        self.sign_in(); Usuario.objects.filter(pk=self.users['secpla'].pk).update(estado='Inactivo')
        self.assertEqual(self.client.get('/perfil/secpla/').status_code,302)
        self.assertNotIn('usuario_id',self.client.session)
    def test_logout_invalidates_the_session(self):
        self.sign_in(); self.client.get('/secpla/logout/secpla/')
        self.assertNotIn('usuario_id',self.client.session)
        self.assertEqual(self.client.get('/perfil/secpla/').status_code,302)
    def test_catalog_contract_for_each_authenticated_role(self):
        for key in self.users:
            self.sign_in(key); response=self.client.get('/secpla/api/departamentos_por_direccion/'+str(self.direction.pk)+'/')
            self.assertEqual(response.status_code,200)
            self.assertEqual(response.json(),[{'id':self.department.pk,'nombre':'DEMO'}])
    def test_csrf_remains_required(self):
        response=Client(enforce_csrf_checks=True).post('/secpla/login/secpla/',{'correo':'secpla@example.test','contraseña':self.secret})
        self.assertEqual(response.status_code,403)
    def test_recovery_does_not_store_the_generated_password_in_audit(self):
        self.sign_in(); user=self.users['territorial']; old=user.contraseña
        attempt=RecuperacionIntento.objects.create(correo=user.correo,perfil=user.perfil,estado='Aprobado')
        response=self.client.post('/secpla/recuperacion/restablecer/'+str(attempt.pk)+'/')
        self.assertEqual(response.status_code,302); attempt.refresh_from_db(); user.refresh_from_db()
        self.assertEqual(attempt.estado,'Completado'); self.assertNotIn('Nueva contraseña',attempt.observacion)
        self.assertNotEqual(user.contraseña,old); self.assertTrue(user.contraseña.startswith('pbkdf2_sha256$'))
    def test_incident_relationships_and_state_timestamps(self):
        kind=TipoIncidencia.objects.create(nombre='DEMO',direccion=self.direction,departamento=self.department)
        item=Incidencia.objects.create(nombre_incidencia='DEMO',direccion_incidencia=self.direction,departamento_incidencia=self.department,tipo_incidencia=kind,estado='Derivada')
        self.assertIsNotNone(item.fecha_derivacion)
        item.estado='Finalizada'; item.save(); self.assertIsNotNone(item.fecha_finalizacion)

    def test_image_dependency_remains_compatible_with_django_validation(self):
        from io import BytesIO
        from PIL import Image
        from django.forms import ImageField
        from django.core.files.uploadedfile import SimpleUploadedFile
        from django.core.exceptions import ValidationError
        image = BytesIO(); Image.new('RGB', (2,2), 'white').save(image,format='PNG')
        field = ImageField()
        self.assertEqual(field.clean(SimpleUploadedFile('demo.png',image.getvalue(),content_type='image/png')).image.format,'PNG')
        with self.assertRaises(ValidationError):
            field.clean(SimpleUploadedFile('invalid.png',b'not-an-image',content_type='image/png'))
