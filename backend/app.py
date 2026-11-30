
# Importamos las librerías
import os
import secrets
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import check_password_hash

app = Flask(__name__)

# CORS: en la nube el frontend (Cloudflare Pages) y el backend (Render) están en dominios distintos,
# así que el navegador solo deja hacer las peticiones si el backend lo permite.
# En FRONTEND_URL ponemos la dirección del frontend; si no está, se permite cualquiera (como antes).
CORS(app, origins=os.environ.get('FRONTEND_URL', '*').split(','))

# Datos para conectarnos a la base de datos.
# En la nube (Neon) nos dan una sola cadena de conexión: postgresql://usuario:contraseña@host/bd?sslmode=require
# La leemos de la variable de entorno DATABASE_URL, así la contraseña no está en el código (el repo es público).
DATABASE_URL = os.environ.get('DATABASE_URL')

# Si no hay DATABASE_URL usamos los datos de siempre (VM de las prácticas 2A y 2B)
DB_NAME = 'juegos_db'
DB_USER = 'juegos_user'
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'juegos_pass')
DB_HOST = os.environ.get('DB_HOST', 'localhost')

# Campos que tiene que traer un juego al añadirlo o editarlo.
CAMPOS_OBLIGATORIOS = ['nombre', 'valoracion', 'etiquetas', 'plataformas', 'fecha',
                       'creador', 'descripcion', 'modos', 'ventas', 'pegi']

# Función para conectarnos a la base de datos
def conectar():
    if DATABASE_URL:
        return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
    return psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, host=DB_HOST,
                            cursor_factory=RealDictCursor)

# Función que pasa la fecha a texto para poder mandarla en JSON
def arreglar_fecha(juego):
    if juego['fecha'] is not None:
        juego['fecha'] = juego['fecha'].isoformat()
    return juego

# Función que devuelve el primer campo obligatorio que falta o está vacío.
def campo_que_falta(datos):
    for campo in CAMPOS_OBLIGATORIOS:
        if datos.get(campo) is None or datos.get(campo) == '' or datos.get(campo) == []:
            return campo
    return None

# Función que comprueba si la petición lleva un token válido
def token_valido():
    cabecera = request.headers.get('Authorization', '')
    token = cabecera.replace('Bearer ', '')
    if token == '':
        return False

    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute('SELECT id FROM usuarios WHERE token = %s', (token,))
    usuario = cursor.fetchone()
    conexion.close()
    return usuario is not None

# Login: si el usuario y la contraseña son correctos devolvemos un token
@app.route('/api/login', methods=['POST'])
def login():
    datos = request.get_json()

    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM usuarios WHERE usuario = %s', (datos.get('usuario'),))
    usuario = cursor.fetchone()

    if usuario is None or not check_password_hash(usuario['password'], datos.get('password', '')):
        conexion.close()
        return jsonify({'error': 'Usuario o contraseña incorrectos'}), 401

    token = secrets.token_hex(32)
    cursor.execute('UPDATE usuarios SET token = %s WHERE id = %s', (token, usuario['id']))
    conexion.commit()
    conexion.close()
    return jsonify({'token': token})

# Listar todos los juegos, de más vendido a menos.
@app.route('/api/juegos', methods=['GET'])
def listar_juegos():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM juegos ORDER BY ventas DESC')
    juegos = cursor.fetchall()
    conexion.close()
    return jsonify([arreglar_fecha(juego) for juego in juegos])

# Ver un juego por su id 
@app.route('/api/juegos/<int:id>', methods=['GET'])
def ver_juego(id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM juegos WHERE id = %s', (id,))
    juego = cursor.fetchone()
    conexion.close()

    if juego is None:
        return jsonify({'error': 'Juego no encontrado'}), 404
    return jsonify(arreglar_fecha(juego))

# Añadir un juego
@app.route('/api/juegos', methods=['POST'])
def anadir_juego():
    if not token_valido():
        return jsonify({'error': 'No autorizado'}), 401

    datos = request.get_json()
    falta = campo_que_falta(datos)
    if falta is not None:
        return jsonify({'error': 'Falta el campo ' + falta}), 400

    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        '''INSERT INTO juegos (nombre, imagen, url, valoracion, etiquetas, plataformas,
                               fecha, creador, descripcion, modos, ventas, pegi)
           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
           RETURNING *''',
        (datos.get('nombre'), datos.get('imagen'), datos.get('url'), datos.get('valoracion'),
         datos.get('etiquetas'), datos.get('plataformas'), datos.get('fecha'), datos.get('creador'),
         datos.get('descripcion'), datos.get('modos'), datos.get('ventas'), datos.get('pegi')))
    juego = cursor.fetchone()
    # Sin commit los cambios no se guardan en la base de datos
    conexion.commit()
    conexion.close()
    return jsonify(arreglar_fecha(juego)), 201

# Editar un juego (hace falta token)
@app.route('/api/juegos/<int:id>', methods=['PUT'])
def editar_juego(id):
    if not token_valido():
        return jsonify({'error': 'No autorizado'}), 401

    datos = request.get_json()
    falta = campo_que_falta(datos)
    if falta is not None:
        return jsonify({'error': 'Falta el campo ' + falta}), 400

    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        '''UPDATE juegos SET nombre = %s, imagen = %s, url = %s, valoracion = %s,
                             etiquetas = %s, plataformas = %s, fecha = %s, creador = %s,
                             descripcion = %s, modos = %s, ventas = %s, pegi = %s
           WHERE id = %s
           RETURNING *''',
        (datos.get('nombre'), datos.get('imagen'), datos.get('url'), datos.get('valoracion'),
         datos.get('etiquetas'), datos.get('plataformas'), datos.get('fecha'), datos.get('creador'),
         datos.get('descripcion'), datos.get('modos'), datos.get('ventas'), datos.get('pegi'), id))
    juego = cursor.fetchone()
    conexion.commit()
    conexion.close()

    # Si no había ningún juego con ese id, el UPDATE no devuelve nada
    if juego is None:
        return jsonify({'error': 'Juego no encontrado'}), 404
    return jsonify(arreglar_fecha(juego))


# Borrar un juego (hace falta token)
@app.route('/api/juegos/<int:id>', methods=['DELETE'])
def borrar_juego(id):
    if not token_valido():
        return jsonify({'error': 'No autorizado'}), 401

    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute('DELETE FROM juegos WHERE id = %s RETURNING id', (id,))
    juego = cursor.fetchone()
    conexion.commit()
    conexion.close()

    if juego is None:
        return jsonify({'error': 'Juego no encontrado'}), 404
    return jsonify({'mensaje': 'Juego borrado'})


# Ruta de salud: Render la consulta para saber si el servicio está vivo (no toca la base de datos)
@app.route('/api/salud', methods=['GET'])
def salud():
    return jsonify({'estado': 'ok'})


if __name__ == '__main__':
    app.run(debug=True)
