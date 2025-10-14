from flask import Flask, jsonify, request  # Importa Flask y funciones para crear el servidor y manejar JSON
import time  # Permite simular demoras con sleep()

app = Flask(__name__)  # Crea la aplicación Flask

# Simula una base de datos de usuarios en un diccionario
users_db = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
    3: {"id": 3, "name": "Charlie", "email": "charlie@example.com"}
}

# Ruta para obtener un usuario por su ID
@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    print(f"Servidor: petición para usuario {user_id}")  # Muestra qué usuario se pide
    time.sleep(2)  # Simula que el servidor tarda 2 segundos en responder

    user = users_db.get(user_id)  # Busca el usuario en la "base de datos"
    if user:
        print(f"Servidor: enviando datos del usuario {user_id}")
        return jsonify({"status": "success", "data": user})  # Devuelve los datos del usuario en formato JSON
    else:
        print(f"Servidor: usuario {user_id} no encontrado")
        return jsonify({"status": "error", "message": "User not found"}), 404  # Devuelve error si no existe

# Ruta para crear un nuevo usuario
@app.route('/api/users', methods=['POST'])
def create_user():
    print("Servidor: petición para crear usuario")
    
    data = request.get_json()  # Recibe los datos enviados por el cliente en formato JSON
    if not data or 'name' not in data or 'email' not in data:  # Valida que tenga los campos necesarios
        return jsonify({"status": "error", "message": "Missing required fields"}), 400
    
    time.sleep(1)  # Simula un pequeño tiempo de procesamiento

    new_id = max(users_db.keys()) + 1  # Calcula el nuevo ID
    new_user = {"id": new_id, "name": data['name'], "email": data['email']}  # Crea el nuevo usuario
    users_db[new_id] = new_user  # Lo agrega a la base de datos

    print(f"Servidor: usuario {new_id} creado correctamente")
    return jsonify({"status": "success", "data": new_user}), 201  # Devuelve el nuevo usuario creado

# Inicia el servidor
if __name__ == '__main__':
    print("Iniciando servidor en http://localhost:5000")  # Mensaje en consola
    app.run(debug=True, host='0.0.0.0', port=5000)  # Ejecuta el servidor Flask
