from django.db import models

class Kategoria(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Producent(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Produkt(models.Model):
    p_key = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.FloatField()

    category = models.ForeignKey(
        Kategoria,
        on_delete=models.CASCADE,
        related_name="products"
    )

    producer = models.ForeignKey(
        Producent,
        on_delete=models.CASCADE,
        related_name="products"
    )

    def __str__(self):
        return self.name