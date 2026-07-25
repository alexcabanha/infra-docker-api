from . import models

def list_products(db):
    return db.query(models.Product).all()