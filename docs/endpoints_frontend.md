# Cine Paradiso · Endpoints del frontend

| # | Módulo | Método | Ruta | Rol |
|---|---|---|---|---|
| 1 | Autenticación e inicio | GET | / | Público |
| 2 | Autenticación e inicio | GET | /login | Público |
| 3 | Autenticación e inicio | POST | /login | Público |
| 4 | Autenticación e inicio | GET | /registro | Público |
| 5 | Autenticación e inicio | POST | /registro | Público |
| 6 | Autenticación e inicio | GET | /login_admin | Público |
| 7 | Autenticación e inicio | POST | /login_admin | Público |
| 8 | Autenticación e inicio | GET | /logout | Público |
| 9 | Cartelera | GET | /index | Público |
| 10 | Cartelera | GET | /pelicula/{pelicula_id}/funciones | Cliente |
| 11 | Compras | GET | /compras/nueva/{funcion_id} | Cliente |
| 12 | Compras | POST | /compras/nueva/{funcion_id} | Cliente |
| 13 | Compras | GET | /compras/nueva/{funcion_id}/revision | Cliente por flujo |
| 14 | Compras | POST | /compras/nueva/{funcion_id}/confirmar | Cliente por flujo |
| 15 | Compras | GET | /compras/{id_compra} | Cliente dueño |
| 16 | Compras | POST | /compras/{id_compra}/cancelar | Cliente dueño |
| 17 | Perfil | GET | /mi_perfil | Cliente |
| 18 | Perfil | POST | /perfil/modificar | Cliente |
| 19 | Administración · Dashboard | GET | /admin/dashboard | Administrador |
| 20 | Administración · Películas | GET | /admin/peliculas | Administrador |
| 21 | Administración · Películas | GET | /admin/importar_peliculas | Administrador |
| 22 | Administración · Películas | POST | /admin/buscar_pelicula_tmdb | Administrador |
| 23 | Administración · Películas | POST | /admin/agregar_pelicula_tmdb | Administrador |
| 24 | Administración · Películas | POST | /admin/eliminar_pelicula/{id_api} | Administrador |
| 25 | Administración · Funciones | GET | /admin/funciones | Administrador |
| 26 | Administración · Funciones | GET | /admin/funciones/{funcion_id} | Administrador |
| 27 | Administración · Funciones | GET | /admin/funciones/{funcion_id}/butacas | Administrador |
| 28 | Administración · Funciones | POST | /admin/funciones/crear | Administrador |
| 29 | Administración · Funciones | POST | /admin/funciones/{funcion_id}/editar | Administrador |
| 30 | Administración · Funciones | POST | /admin/funciones/{funcion_id}/eliminar | Administrador |
| 31 | Administración · Servicios | GET | /admin/servicios | Administrador |
| 32 | Administración · Servicios | POST | /admin/servicios/nuevo | Administrador |
| 33 | Administración · Servicios | POST | /admin/servicios/{id_servicio}/editar | Administrador |
| 34 | Administración · Servicios | POST | /admin/servicios/{id_servicio}/eliminar | Administrador |
| 35 | Administración · QR | GET | /admin/qr | Administrador |
| 36 | Administración · QR | POST | /admin/qr | Administrador |
| GET | /perfil | Tiene una plantilla propia con un enlace a sí misma. El menú de clientes lleva a /mi_perfil. |
| GET | /admin/validacion_qr | Es un alias que redirige a /admin/qr. El menú del panel enlaza directamente a /admin/qr. |
| GET | /admin/formulario_validar_qr | Renderiza la plantilla del formulario. La opción del menú apunta a /admin/qr. |
| POST | /admin/formulario_validar_qr | El formulario activo envía el POST a /admin/qr. |