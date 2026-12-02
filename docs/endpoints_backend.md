# Cine Paradiso · Endpoints del backend

| # | Módulo | Método | Ruta | Rol |
|---|---|---|---|---|
| 1 | Autenticación | POST | /auth/registro | Público |
| 2 | Autenticación | POST | /auth/login | Público |
| 3 | Cartelera | GET | /cartelera | Público |
| 4 | Cartelera | GET | /peliculas/{pelicula_id}/funciones | Público |
| 5 | Funciones y salas | GET | /salas | Administrador previsto |
| 6 | Funciones y salas | GET | /funciones | Público |
| 7 | Funciones y salas | GET | /funciones/{funcion_id} | Público |
| 8 | Funciones y salas | GET | /funciones/{funcion_id}/butacas | Público |
| 9 | Funciones y salas | POST | /funciones | Administrador previsto |
| 10 | Funciones y salas | PATCH | /funciones/{funcion_id} | Administrador previsto |
| 11 | Funciones y salas | DELETE | /funciones/{funcion_id} | Administrador previsto |
| 12 | Compras | POST | /compras | Cliente |
| 13 | Compras | GET | /compras/{id_compra} | Cliente dueño |
| 14 | Compras | POST | /compras/{id_compra}/cancelacion | Cliente dueño |
| 15 | Servicios | GET | /servicios | Público |
| 16 | Servicios | POST | /servicios | Administrador |
| 17 | Servicios | PATCH | /servicios/{id_servicio} | Administrador |
| 18 | Servicios | DELETE | /servicios/{id_servicio} | Administrador |
| 19 | Perfil | GET | /usuarios/me | Cliente |
| 20 | Perfil | PATCH | /usuarios/me | Cliente |
| 21 | Perfil | GET | /usuarios/me/historial | Cliente |
| 22 | Administración · Dashboard | GET | /backoffice/dashboard | Administrador |
| 23 | Administración · Películas | GET | /backoffice/peliculas | Administrador |
| 24 | Administración · Películas | POST | /backoffice/buscar_peliculas_tmdb | Administrador |
| 25 | Administración · Películas | POST | /backoffice/agregar_pelicula_tmdb | Administrador |
| 26 | Administración · Películas | DELETE | /backoffice/eliminar_pelicula_tmdb | Administrador |
| 27 | Administración · QR | POST | /qr/validaciones | Administrador |
| GET | /locales | Implementado en Carteleras. La interfaz de administración consulta GET /salas y la pantalla de funciones recibe local y sala en GET /peliculas/{pelicula_id}/funciones. |