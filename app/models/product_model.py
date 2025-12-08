from app.utils.db import db
from bson.objectid import ObjectId

class ProductModel:
    @staticmethod
    def get_all():
        # Accedemos a la colección 'products'
        cursor = db.db.products.find()
        # Convertimos _id a string para que sea serializable
        products = []
        for doc in cursor:
            doc['_id'] = str(doc['_id'])
            products.append(doc)
        return products

    @staticmethod
    def create(data):
        new_product = {
            "sku": data.get("sku"),
            "nombre": data.get("nombre"),
            "cantidad": data.get("cantidad")
        }
        result = db.db.products.insert_one(new_product)
        return str(result.inserted_id)
    
    @staticmethod
    def delete(product_id):
        result = db.db.products.delete_one({"_id": ObjectId(product_id)})
        return result.deleted_count > 0
    
    @staticmethod
    def update(product_id, data):
        updated_product = {
            "sku": data.get("sku"),
            "nombre": data.get("nombre"),
            "cantidad": data.get("cantidad")
        }
        result = db.db.products.update_one(
            {"_id": ObjectId(product_id)},
            {"$set": updated_product}
        )
        return result.modified_count > 0
    
    @staticmethod
    def get_by_id(product_id):
        doc = db.db.products.find_one({"_id": ObjectId(product_id)})
        if doc:
            doc['_id'] = str(doc['_id'])
        return doc