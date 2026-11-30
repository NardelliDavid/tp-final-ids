from werkzeug.security import check_password_hash, generate_password_hash
# Importamos las funciones de acceso a datos desde repositories para mantener
from ..repositories.perfil import (
    buscar_usuario_por_email,
    actualizar_password_usuario,
    actualizar_nombre_usuario,
    obtener_compras_usuario,
    obtener_entradas_compra,
    obtener_servicios_compra,
    obtener_peliculas_vistas,
)


# Lógica del endpoint GET /usuarios/me (Consulta de perfil)
def consultar_datos_perfil(email_usuario):
    try:
        # Buscamos al usuario en la BD usando el email extraído del token validado
        usuario = buscar_usuario_por_email(email_usuario)
        if usuario:
            # SEGURIDAD: Armamos un diccionario limpio devolviendo solo datos públicos
            # del usuario; nunca exponemos 'password_hash' en la respuesta JSON
            return {
                "id": usuario["id"],
                "nombre": usuario["nombre"],
                "email": usuario["email"],
                "rol": usuario["rol"]
            }, 200

        return {"mensaje": "Usuario no encontrado"}, 404
    except Exception:
        return {"mensaje": "Hubo un error al conectar con la base de datos"}, 500


# Lógica del endpoint PATCH /usuarios/me (Actualización parcial de datos)
# Se usa PATCH (y no PUT) para modificar parcialmente solo el nombre, o solo clave o ambos
def actualizar_datos_perfil(email_usuario, nombre_nuevo, pwd_actual, pwd_nueva):
    try:
        usuario = buscar_usuario_por_email(email_usuario)
        if not usuario:
            return {"mensaje": "Usuario no encontrado"}, 404

        # CASO A: Cambio de contraseña
        if pwd_nueva:
            # Regla de seguridad: exige ingresar la contraseña actual antes de cambiarla
            if not pwd_actual:
                return {"mensaje": "Para cambiar la contraseña hay que enviar la actual"}, 400

            # Compara la clave escrita contra el hash guardado en MySQL sin desencriptarlo
            if not check_password_hash(usuario["password_hash"], pwd_actual):
                return {"mensaje": "La contraseña actual es incorrecta"}, 401

            # Encriptamos la nueva contraseña (función unidireccional con sal) antes de guardar
            nuevo_hash = generate_password_hash(pwd_nueva)
            actualizar_password_usuario(usuario["id"], nuevo_hash)

        # CASO B: Cambio de nombre (independiente del cambio de contraseña)
        if nombre_nuevo:
            actualizar_nombre_usuario(usuario["id"], nombre_nuevo)

        return {"mensaje": "El usuario se ha actualizado."}, 200
    except Exception:
        return {"mensaje": "Datos inválidos."}, 400


# Lógica del endpoint GET /usuarios/me/historial (Ensamblado de compras y películas vistas)
def consultar_historial_usuario(email_usuario):
    try:
        usuario = buscar_usuario_por_email(email_usuario)
        if not usuario:
            return {"mensaje": "Usuario no encontrado"}, 404

        # Traemos las compras base y las enriquecemos con sus entradas y combos asociados
        compras_raw = obtener_compras_usuario(usuario["id"])
        lista_compras_final = []

        for c in compras_raw:
            compra_id = c["id"]
            entradas = obtener_entradas_compra(compra_id)
            # Formateamos las butacas a una lista legible para el frontend (ej. ["c7", "c8"])
            butacas = [f"c{e['columna']}" for e in entradas]
            servicios = obtener_servicios_compra(compra_id)

            # SERIALIZACIÓN JSON: Convertimos objetos 'datetime' a texto estándar (.isoformat)
            # y 'Decimal' de MySQL a número decimal nativo (float) para evitar errores en jsonify
            lista_compras_final.append({
                "id": compra_id,
                "fecha": c["fecha"].isoformat() if c["fecha"] else "",
                "estado": c["estado"],
                "pelicula": c["pelicula"],
                "local": c["local"],
                "sala": c["sala"],
                "inicio": c["inicio"].isoformat() if c["inicio"] else "",
                "butacas": butacas,
                "servicios": servicios,
                "total": float(c["total"])
            })

        # Regla de negocio: solo figuran como "vistas" las compras cuyo QR ya fue validado ('utilizada')
        peliculas_vistas = obtener_peliculas_vistas(usuario["id"])
        for p in peliculas_vistas:
            if p["fecha_funcion"]:
                p["fecha_funcion"] = p["fecha_funcion"].isoformat()

        return {
            "compras": lista_compras_final,
            "peliculas_vistas": peliculas_vistas
        }, 200

    except Exception:
        return {"mensaje": "Hubo un error al procesar el historial en la base de datos"}, 500
