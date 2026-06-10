from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///peliculas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Pelicula(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    genero = db.Column(db.String(50), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "calificacion": self.calificacion
        }



# Obtener todas las películas (GET)
@app.route('/peliculas', methods=['GET'])
def get_peliculas():
    peliculas = Pelicula.query.all()
    return jsonify([p.to_dict() for p in peliculas]), 200

# Crear una nueva película (POST)
@app.route('/peliculas', methods=['POST'])
def add_pelicula():
    data = request.get_json()
    nueva_pelicula = Pelicula(
        titulo=data['titulo'],
        genero=data['genero'],
        calificacion=data['calificacion']
    )
    db.session.add(nueva_pelicula)
    db.session.commit()
    return jsonify(nueva_pelicula.to_dict()), 201

# Actualizar una película existente (PUT)
@app.route('/peliculas/<int:id>', methods=['PUT'])
def update_pelicula(id):
    pelicula = Pelicula.query.get_or_404(id)
    data = request.get_json()
    
    pelicula.titulo = data.get('titulo', pelicula.titulo)
    pelicula.genero = data.get('genero', pelicula.genero)
    pelicula.calificacion = data.get('calificacion', pelicula.calificacion)
    
    db.session.commit()
    return jsonify(pelicula.to_dict()), 200

# Eliminar una película (DELETE)
@app.route('/peliculas/<int:id>', methods=['DELETE'])
def delete_pelicula(id):
    pelicula = Pelicula.query.get_or_404(id)
    db.session.delete(pelicula)
    db.session.commit()
    return jsonify({"mensaje": "Película eliminada"}), 200


if __name__ == '__main__':
    with app.app_context():
        db.create_all() # Esto crea la base de datos mágicamente
    app.run(debug=True)