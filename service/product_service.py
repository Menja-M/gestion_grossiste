from django.core.paginator import Paginator

import config
from app.models import Product

class ProductService:
    def __init__(self):
        self.product = Product

    def findAll(self):
        return self.product.objects.all()

    def strFindAll(self):
        return [str(c) for c in self.findAll()]

    def getObjectPage(self, i:int):
        products = self.findAll()
        paginator = Paginator(products, 10)
        page = paginator.page(i)
        return page
