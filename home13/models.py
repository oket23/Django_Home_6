from django.db import models

class Person(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="ПІБ")
    city = models.CharField(max_length=100, verbose_name="Місто")
    info = models.TextField(verbose_name="Додаткова інформація")

    class Meta:
        verbose_name = "Людина"
        verbose_name_plural = "Люди"
        ordering = ['full_name']

    def __str__(self):
        return f"{self.full_name} ({self.city})"