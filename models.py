from django.db import models


class Booking(models.Model):
    first_name = models.CharField(max_length=200)
    reservation_date = models.DateField()
    reservation_slot = models.IntegerField(default=10)

    def __str__(self):
        return f"{self.first_name} ({self.reservation_date} - {self.reservation_slot})"


class Menu(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    menu_item_description = models.TextField(max_length=1000, default="")

    def __str__(self):
        return self.name