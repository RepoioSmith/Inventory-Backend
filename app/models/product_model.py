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