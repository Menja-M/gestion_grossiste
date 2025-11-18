import config

from app.models import Packing


class PackingService:
    def __init__(self):
        self.packing = Packing

    def findAll(self):
        return self.packing.objects.all()

    def strFindAll(self):
        return [str(p) for p in self.findAll()]