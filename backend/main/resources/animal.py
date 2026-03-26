from flask import request
from flask_restful import Resource

ANIMALES = {
    1: {'nombre': 'Pepe', 'raza': 'Labrador'},
    2: {'nombre': 'Mona', 'raza': 'Caniche'}
}

class Animal(Resource):
    def get(self, id):
        if int(id) in ANIMALES:
            return ANIMALES[int(id)], 200
        return 'El animal no existe', 404

    def put(self, id):
        if int(id) in ANIMALES:
            data = request.get_json()
            animal = ANIMALES[int(id)]
            animal.update(data)
            return 'Animal actualizado con éxito', 200
        return 'El animal no existe', 404

    def delete(self, id):
        if int(id) in ANIMALES:
            del ANIMALES[int(id)]
            return 'Animal eliminado con éxito', 200
        return 'El animla no exixte', 404

class Animales(Resource):
    def get(self):
        return ANIMALES, 200

    def post(self):
        animal = request-get_json()
        id = int(max(ANIMALES.keys())) + 1
        ANIMALES[id] = animal
        return ANIMALES[id], 201
