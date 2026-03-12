from django.db import models

class Produkt(models.Model):
    p_key = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.FloatField()

    def __str__(self):
        return self.name