#Los recursos que mi servidor tendra disponible
from typing import ClassVar

from flask_restful import Resource

from flask import make_response, render_template, request

from extensiones import inicializar_db

cliente = inicializar_db()

# Vamos a crear Recursos - Para nosotros poder crear recursos
# lo haremos a través de clases y objetos

class HolaMundo(Resource):
    # Los recursos van a poder ejecutar dos acciones -> métodos
    def get(self):
        return {'hola': 'hola mundo'}

# Será un recurso
class PantallaInicio(Resource):
    def get(self):
        #renderizamos el contenido del archivo html
        contenido = render_template('index.html')

        #Retormanos el contenido renderizado en una respuesta
        return make_response(contenido)

class Despedida(Resource):
    def get(self):
        return 'Adios'

class InicioSesion(Resource):
    def get(self):

        contenido = render_template('login.html')

        return make_response(contenido)

    def post(self):
        print('ESTO SE EJECUTA CUANDO SE LLAMA A UN POST')
        datos = request.form.to_dict()

        print(datos)
        if datos['password'] == 'hola123' and datos['correo'] == 'hola@correo.com':
            return 'Bienvenido'
        else:
            return 'Datos Incorrecto'

class CrearCuenta(Resource):
    def get(self):

        contenido = render_template('CrearCuenta.html')

        return make_response(contenido)
    def post(self):

        datos = request.form.to_dict()

        print(datos)
        cliente.table('usuarios').insert(datos).execute()
        #va a guardar la informacion en la tabla usuarios
        return "Correcto"