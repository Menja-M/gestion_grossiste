from django.db import models


class User(models.Model):
    username = models.CharField(max_length=200)
    contact = models.CharField(max_length=50)
    role = models.CharField(max_length=100, choices={
        'supplier': 'fournisseur',
        'customer': 'client'
    })


class Packing(models.Model):
    type = models.CharField(max_length=255)
    quantity = models.IntegerField()
    unitary_cost = models.IntegerField()
    amount = models.IntegerField()
    capacity = models.CharField(max_length=100)

    def __str__(self):
        return self.type


class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.DO_NOTHING)
    packing = models.ForeignKey(Packing, on_delete=models.DO_NOTHING)
    unitary_cost = models.IntegerField()
    stock = models.IntegerField()
    sale_cost = models.IntegerField()
    amount = models.IntegerField(null=True, default=0)
    added_date = models.DateTimeField(null=True)

    def getAmount(self):
        return self.quantity * self.unitary_cost

    def __str__(self):
        return self.name


class Purchase(models.Model):
    added_date = models.DateTimeField()
    supplier = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    status = models.CharField(max_length=200)
    total = models.IntegerField()


class Sale(models.Model):
    added_date = models.DateTimeField()
    customer = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    status = models.CharField(max_length=200)
    total = models.IntegerField()


class PurchaseLine(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING)
    packing = models.ForeignKey(Packing, null=True, on_delete=models.DO_NOTHING)
    quantity = models.IntegerField(null=True, default=0)


class SaleLine(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    packing = models.ForeignKey(Packing, on_delete=models.DO_NOTHING)
    quantity = models.IntegerField(null=True, default=0)
