from flask import Blueprint, jsonify, request
from app.models.product_model import ProductModel

# Definimos el Blueprint
product_bp = Blueprint('product_bp', __name__)

@product_bp.route('/', methods=['GET'])
def get_products():
    products = ProductModel.get_all()
    return jsonify(products), 200

@product_bp.route('/<product_id>', methods=['GET'])
def get_product_by_id(product_id):
    product = ProductModel.get_by_id(product_id)
    if product:
        return jsonify(product), 200
    else:
        return jsonify({"error": "Producto no encontrado"}), 404

@product_bp.route('/', methods=['POST'])
def create_product():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    product_id = ProductModel.create(data)
    return jsonify({"message": "Producto creado", "id": product_id}), 201

@product_bp.route('/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    success = ProductModel.delete(product_id)
    if success:
        return jsonify({"message": "Producto eliminado"}), 200
    else:
        return jsonify({"error": "Producto no encontrado"}), 404
    
@product_bp.route('/<product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    success = ProductModel.update(product_id, data)
    if success:
        return jsonify({"message": "Producto actualizado"}), 200
    else:
        return jsonify({"error": "Producto no encontrado o no modificado"}), 404
    
