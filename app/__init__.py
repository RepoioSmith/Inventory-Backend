from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
from app.utils.db import db
from app.routes.product_routes import product_bp

def create_app():
    # 1. Cargar variables de entorno
    load_dotenv()

    # 2. Inicializar Flask
    app = Flask(__name__)
    CORS(app) # Permitir peticiones externas

    # 3. Inicializar Base de Datos
    try:
        db.initialize()
    except Exception as e:
        print(f"Error al conectarse a BD: {e}")

    # 4. Registrar Blueprints (Rutas)
    app.register_blueprint(product_bp, url_prefix='/api/products')

    @app.route('/')
    def index():
        return {"status": "API conectada", "author": "Marco Leon Aldaco"}

    return app