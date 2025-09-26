from django.db import models
from django.urls import reverse

# Create your models here.


class MenuItem(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to="menu_items/", blank=True, null=True)

    class Meta:
        ordering = ["name"]  # Alphabetical order by default

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("menu_item_detail", args=[str(self.id)])
