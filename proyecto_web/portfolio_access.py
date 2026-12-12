"""Fail closed for the independent demo's existing session-based roles."""
from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from django.utils.deprecation import MiddlewareMixin

ROLES = {'SECPLA', 'Dirección', 'Departamento', 'Territorial', 'Cuadrilla'}
MODULE_ROLES = {'direccion': 'Dirección', 'departamento': 'Departamento', 'territorial': 'Territorial', 'cuadrilla': 'Cuadrilla'}
PUBLIC = {'login_por_perfil', 'login_usuario', 'recuperar_cuenta', 'salir_secpla'}

class PortfolioAccessMiddleware(MiddlewareMixin):
    def process_view(self, request, view, args, kwargs):
        module = view.__module__.split('.')[0]
        name = view.__name__
        owned = module in {'SECPLA', 'auth_perfil', 'incidencia', 'direccion', 'departamento', 'territorial', 'cuadrilla', 'tipo_incidencia', 'solicitud', 'encuesta', 'pregunta'}
        if not owned or (module == 'SECPLA' and name in PUBLIC):
            return None
        from SECPLA.models import Usuario
        user = Usuario.objects.filter(id=request.session.get('usuario_id'), estado='Activo').first()
        if user is None or user.perfil not in ROLES:
            request.session.flush()
            return redirect('/secpla/login/secpla/')
        if request.session.get('perfil') != user.perfil:
            request.session.flush()
            return redirect('/secpla/login/secpla/')
        expected = MODULE_ROLES.get(module)
        if module == 'SECPLA':
            expected = {'vista_direccion': 'Dirección', 'vista_departamento': 'Departamento', 'vista_territorial': 'Territorial', 'vista_cuadrilla': 'Cuadrilla'}.get(name, 'SECPLA')
            if name == 'obtener_departamentos_por_direccion':
                expected = None
        if module == 'auth_perfil':
            expected = next((role for part, role in MODULE_ROLES.items() if part in view.__module__), None)
        if expected and user.perfil != expected:
            return HttpResponseForbidden('No tienes permisos para esta acción.')
        return None
