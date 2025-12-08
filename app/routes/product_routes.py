from flask import Blueprint, jsonify, request
from app.models.product_model import ProductModel

# Definimos el Blueprint
product_bp = Blueprint('product_bp', __name__)

@product_bp.route('/', methods=['GET'])
def get_products():
    products = ProductModel.get_all()
    return jsonify(products), 200

@product_bp.route('/', methods=['POST'])
def create_product():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    product_id = ProductModel.create(data)
    return jsonify({"message": "Producto creado", "id": product_id}), 201