from db.conexion_db import conexion


def buscar_usuario_por_email(email_usuario):
    conn = conexion()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, nombre, email, rol, password_hash FROM usuarios WHERE email = %s", (email_usuario,))
    usuario = cursor.fetchone()
    cursor.close()
    conn.close()
    return usuario


def actualizar_password_usuario(usuario_id, nuevo_hash):
    conn = conexion()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET password_hash = %s WHERE id = %s", (nuevo_hash, usuario_id))
    conn.commit()
    cursor.close()
    conn.close()


def actualizar_nombre_usuario(usuario_id, nombre_nuevo):
    conn = conexion()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET nombre = %s WHERE id = %s", (nombre_nuevo, usuario_id))
    conn.commit()
    cursor.close()
    conn.close()


def obtener_compras_usuario(usuario_id):
    conn = conexion()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT 
            c.id, c.fecha, c.estado, c.total,
            p.titulo AS pelicula, s.local, s.nombre AS sala, f.inicio
        FROM compras c
        JOIN entradas e ON c.id = e.compra_id
        JOIN funciones f ON e.funcion_id = f.id
        JOIN peliculas p ON f.pelicula_id = p.id
        JOIN salas s ON f.sala_id = s.id
        WHERE c.usuario_id = %s
        GROUP BY c.id
    """
    cursor.execute(query, (usuario_id,))
    compras = cursor.fetchall()
    cursor.close()
    conn.close()
    return compras


def obtener_entradas_compra(compra_id):
    conn = conexion()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT fila, columna FROM entradas WHERE compra_id = %s", (compra_id,))
    entradas = cursor.fetchall()
    cursor.close()
    conn.close()
    return entradas


def obtener_servicios_compra(compra_id):
    conn = conexion()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT s.nombre, cs.cantidad 
        FROM compra_servicios cs
        JOIN servicios s ON cs.servicio_id = s.id
        WHERE cs.compra_id = %s
    """
    cursor.execute(query, (compra_id,))
    servicios = cursor.fetchall()
    cursor.close()
    conn.close()
    return servicios


def obtener_peliculas_vistas(usuario_id):
    conn = conexion()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT DISTINCT p.id AS pelicula_id, p.titulo, p.poster_url, f.inicio AS fecha_funcion
        FROM compras c
        JOIN entradas e ON c.id = e.compra_id
        JOIN funciones f ON e.funcion_id = f.id
        JOIN peliculas p ON f.pelicula_id = p.id
        WHERE c.usuario_id = %s AND c.estado = 'utilizada'
    """
    cursor.execute(query, (usuario_id,))
    vistas = cursor.fetchall()
    cursor.close()
    conn.close()
    return vistas
