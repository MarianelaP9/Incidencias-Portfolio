# Contrato local de acceso

La demo mantiene los formularios y rutas existentes. Login por perfil verifica una contraseña hasheada y una cuenta activa; al autenticar renueva la sesión. Las vistas de aplicación requieren una sesión propia vigente y el rol del servidor. SECPLA administra sus rutas; Dirección, Departamento, Territorial y Cuadrilla acceden a sus módulos. Cierre de sesión invalida la sesión, no solo redirige.

GET `/secpla/api/departamentos_por_direccion/{direccion_id}/`: sesión autenticada de cualquiera de los cinco roles; responde HTTP 200, application/json, una lista de objetos `{id: entero, nombre: texto}` de departamentos activos de la dirección solicitada. Sin sesión devuelve 302 al login local. Acceder a operaciones de otro rol devuelve 403. Los catálogos compartidos no conceden permisos administrativos.

La demostración usa solo el PostgreSQL local de esta copia. No se modifica ningún servicio del equipo y no se envían datos a Postman u otros workspaces.
