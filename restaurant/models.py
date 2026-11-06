from django.core.validators import MinValueValidator
from django.db import models


class Booking(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    guest_number = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    reservation_date = models.DateTimeField()
    comment = models.CharField(max_length=1000, blank=True)

    class Meta:
        ordering = ["reservation_date"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Menu(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="menu_items/", blank=True)

    def __str__(self):
        return self.name