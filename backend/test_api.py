# Script que prueba la API sin usar el frontend.
# Antes hay que arrancar el servidor con: python app.py
# Cada prueba hace una petición y comprueba con assert el código de respuesta.
# Si algo falla, el script se para en ese assert y dice en qué línea ha sido.
# Al final la base de datos se queda igual que estaba, porque el juego de prueba se borra.
#
# Para probar el backend desplegado en la nube se le pasa la URL:
#   python test_api.py https://juegos-backend.onrender.com/api
#   (también se puede usar ADMIN_PASSWORD=... si se ha cambiado la contraseña de admin)
import os
import sys
import requests

URL = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:5000/api'
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'admin')
print('Probando', URL)

# Si el backend está dormido (plan gratis de Render) la primera petición tarda en contestar
requests.get(URL + '/salud', timeout=120)

# Juego de prueba que vamos a crear
juego = {
    'nombre': 'Juego de prueba',
    'imagen': '/img/prueba.png',
    'url': 'https://example.com',
    'valoracion': 50,
    'etiquetas': ['Test'],
    'plataformas': ['PC'],
    'fecha': '2026-01-01',
    'creador': 'Nosotros',
    'descripcion': 'Juego creado por el script de test',
    'modos': ['Un jugador'],
    'ventas': 1,
    'pegi': 3
}

# Listar juegos sin token: cualquiera puede verlos, y vienen de más vendido a menos
respuesta = requests.get(URL + '/juegos')
assert respuesta.status_code == 200
ventas = [j['ventas'] for j in respuesta.json()]
assert ventas == sorted(ventas, reverse=True)
print('OK listar juegos:', len(respuesta.json()), 'juegos, ordenados por ventas')

# Crear un juego sin token tiene que fallar
respuesta = requests.post(URL + '/juegos', json=juego)
assert respuesta.status_code == 401
print('OK crear sin token da 401')

# Login con contraseña mala tiene que fallar
respuesta = requests.post(URL + '/login', json={'usuario': 'admin', 'password': 'mala'})
assert respuesta.status_code == 401
print('OK login con contraseña mala da 401')

# Login bueno: nos quedamos con el token para las siguientes peticiones
respuesta = requests.post(URL + '/login', json={'usuario': 'admin', 'password': ADMIN_PASSWORD})
assert respuesta.status_code == 200
token = respuesta.json()['token']
cabeceras = {'Authorization': 'Bearer ' + token}
print('OK login, token recibido')

# Crear un juego al que le faltan campos tiene que fallar
respuesta = requests.post(URL + '/juegos', json={'nombre': 'Solo nombre'}, headers=cabeceras)
assert respuesta.status_code == 400
print('OK crear sin todos los campos da 400:', respuesta.json()['error'])

# Crear un juego con token
respuesta = requests.post(URL + '/juegos', json=juego, headers=cabeceras)
assert respuesta.status_code == 201
id = respuesta.json()['id']
print('OK juego creado con id', id)

# Comprobar que el juego está en la base de datos
respuesta = requests.get(URL + '/juegos/' + str(id))
assert respuesta.status_code == 200
assert respuesta.json()['nombre'] == 'Juego de prueba'
print('OK el juego aparece en la base de datos')

# Editar sin token tiene que fallar
juego['nombre'] = 'Juego editado'
respuesta = requests.put(URL + '/juegos/' + str(id), json=juego)
assert respuesta.status_code == 401
print('OK editar sin token da 401')

# Editar el juego con token y comprobar que ha cambiado
respuesta = requests.put(URL + '/juegos/' + str(id), json=juego, headers=cabeceras)
assert respuesta.status_code == 200
respuesta = requests.get(URL + '/juegos/' + str(id))
assert respuesta.json()['nombre'] == 'Juego editado'
print('OK juego editado')

# Borrar sin token tiene que fallar
respuesta = requests.delete(URL + '/juegos/' + str(id))
assert respuesta.status_code == 401
print('OK borrar sin token da 401')

# Borrar el juego con token
respuesta = requests.delete(URL + '/juegos/' + str(id), headers=cabeceras)
assert respuesta.status_code == 200
print('OK juego borrado')

# Comprobar que ya no existe, ni para verlo ni para borrarlo otra vez
respuesta = requests.get(URL + '/juegos/' + str(id))
assert respuesta.status_code == 404
respuesta = requests.delete(URL + '/juegos/' + str(id), headers=cabeceras)
assert respuesta.status_code == 404
print('OK el juego ya no existe')

print('Todos los tests han pasado')
