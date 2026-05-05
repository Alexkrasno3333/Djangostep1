from django.db import models
# Create your models here.


class Shop(models.Model):
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    product = models.CharField(max_length=100)
