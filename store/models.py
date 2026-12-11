from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    description = models.TextField()
    image = models.CharField(max_length=500, default="https://via.placeholder.com/300")

    def __str__(self):
        return self.name