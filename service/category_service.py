import config
from app.models import Category

class CategoryService:
    def __init__(self):
        self.category = Category

    def findAll(self):
        return self.category.objects.all()

    def strFindAll(self):
        return [str(c) for c in self.findAll()]
