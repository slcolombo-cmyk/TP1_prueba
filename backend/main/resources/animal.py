from flask_restful import Resource

ANIMALES = {
    1: {'nombre': 'Pepe', 'raza': 'Labrador'},
    2: {'nombre': 'Mona', 'raza': 'Caniche'}
}

class Animal(Resource):
    def get(self, id):
        if int{id} in ANIMALES:
            return ANIMALES[int(id)], 200
        return 'El animal no existe', 404
